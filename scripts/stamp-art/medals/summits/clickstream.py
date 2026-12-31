"""Monthly English-Wikipedia 'clickstream' dumps (dumps.wikimedia.org/other/clickstream), December 2025 - November 2026.
For every article: the sum of all (referrer -> article) pair counts of that month. Pairs seen 10 times or fewer in a month are not in the
dump, so the sum is a LOWER BOUND of the month's human page views. Used because the per-article page-view service allows this client
only about 500 requests an hour. Two downloads at a time, streamed (nothing but the per-month totals >= 40 is kept on disk)."""
import subprocess, sys, os, time, concurrent.futures as cf

UA = "Mozilla/5.0 (compatible; map-lookup/0.1)"
MONTHS = ["2025-12", "2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"]
MIN = 40

def one(m):
    out = "clickstream/%s.tsv" % m
    if os.path.exists(out):
        return m, "have"
    url = "https://dumps.wikimedia.org/other/clickstream/%s/clickstream-enwiki-%s.tsv.gz" % (m, m)
    tmp = out + ".part"
    cmd = ("set -o pipefail; curl -sS --fail --retry 3 --retry-delay 20 -A '%s' '%s' | gzip -dc | "
           "awk -F'\\t' '{a[$2]+=$4} END{for(k in a) if (a[k]>=%d) print k \"\\t\" a[k]}' > '%s'") % (UA, url, MIN, tmp)
    t = time.time()
    r = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True)
    if r.returncode != 0:
        return m, "FAILED rc=%s %s" % (r.returncode, r.stderr[:300])
    os.replace(tmp, out)
    return m, "ok %.0fs %d bytes" % (time.time() - t, os.path.getsize(out))

if __name__ == "__main__":
    months = sys.argv[1:] or MONTHS
    with cf.ThreadPoolExecutor(max_workers=2) as ex:
        for m, msg in ex.map(one, months):
            print(m, msg); sys.stdout.flush()
    print("ALL DONE")
