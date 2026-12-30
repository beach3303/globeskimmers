// npm run reach-check — where a stamp can be earned (founder, 2026-12-30). The named pieces of the worker are lifted out
// as they are written and run with a stand-in database and KV; nothing here talks to the live services.
import fs from 'node:fs';
import vm from 'node:vm';
import { DatabaseSync } from 'node:sqlite';
export const ROOT = new URL('../../../', import.meta.url);
const SRC = fs.readFileSync(new URL('cloudflare-worker-v7.12.js', ROOT), 'utf8').split('\n');
export function lift(names) {
  const out = [];
  for (const n of names) {
    const i = SRC.findIndex((l) => new RegExp(`^(async function|function|const) ${n}\\b`).test(l));
    if (i < 0) throw new Error('not found in the worker: ' + n);
    let j = i;
    const oneLine = /;\s*(\/\/.*)?$/.test(SRC[i]) && !/[\[{(]\s*(\/\/.*)?$/.test(SRC[i]);
    if (!oneLine) { j = i + 1; while (!/^(\}|\];|\};|\);)\s*(\/\/.*)?$/.test(SRC[j])) j++; }
    out.push(SRC.slice(i, j + 1).join('\n'));
  }
  return out.join('\n');
}
// D1 stand-in on node:sqlite: prepare(sql).bind(...).all() / .first()
export function d1(setup) {
  const db = new DatabaseSync(':memory:');
  db.exec(setup);
  const stmt = (sql, args = []) => ({
    bind: (...a) => stmt(sql, a),
    all: async () => ({ results: db.prepare(sql).all(...args).map((r) => ({ ...r })) }),
    first: async () => { const r = db.prepare(sql).get(...args); return r ? { ...r } : null; },
  });
  return { prepare: (sql) => stmt(sql), _db: db };
}
export function kv() {
  const m = new Map(); const calls = { get: 0, put: 0 };
  return { calls, get: async (k, o) => { calls.get++; const v = m.get(k); return v == null ? null : o?.type === 'json' ? JSON.parse(v) : v; }, put: async (k, v) => { calls.put++; m.set(k, v); }, _m: m };
}
export function world(names, extra = '') {
  const ctx = vm.createContext({ console, Math, JSON, Number, String, Array, Map, Set, Date, RegExp, Promise, Object, Intl, URL });
  vm.runInContext(lift(names) + '\n' + extra + `\nglobalThis.__x = { ${names.join(', ')} };`, ctx);
  return ctx.__x;
}
