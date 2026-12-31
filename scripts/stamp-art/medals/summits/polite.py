"""Polite, cached HTTP helper (copied from the sister 'rocks' job and adapted: own cache folder, own per-host spacing,
and it also LOOKS AT (never writes) the sister job's time stamps so the two jobs do not fire at the same service together).
One fixed generic User-Agent, per-host spacing, back-off on 429/5xx. Every response is cached on disk -> resume-safe."""
import urllib.request, urllib.parse, urllib.error, time, json, os, hashlib, sys

UA = "Mozilla/5.0 (compatible; map-lookup/0.1)"
HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "cache")
SISTER_CACHE = os.path.join(os.path.dirname(HERE), "rocks", "cache")
os.makedirs(CACHE, exist_ok=True)

# minimum seconds between requests, per host group
GAP = {
    "query.wikidata.org": 4.0,
    "overpass.openstreetmap.fr": 12.0,   # 30 s and 45 s were tried too: the server refused connections every few minutes whatever the pace
    "overpass-api.de": 12.0,
    "wikimedia-api": 7.6,      # ONE budget for every Wikimedia API call (action API and REST): live tests showed about 500 requests an hour are allowed for this client name
    "dumps.wikimedia.org": 2.0,
}
DEFAULT_GAP = 3.0
_last = {}
STATS = {"requests": 0, "429": 0, "cache_hits": 0}

def _group(host, url=""):
    if host == "query.wikidata.org":
        return host
    if host == "dumps.wikimedia.org":
        return host
    if host.endswith("wikipedia.org") or host.endswith("wikidata.org") or host.endswith("wikimedia.org"):
        return "wikimedia-api"
    return host

def _wait(host, url=""):
    g = _group(host, url)
    gap = GAP.get(g, DEFAULT_GAP)
    stamp = os.path.join(CACHE, "_stamp_" + g.replace(".", "_"))
    last = _last.get(g, 0.0)
    for s in (stamp, os.path.join(SISTER_CACHE, "_stamp_" + g.replace(".", "_"))):
        try:
            last = max(last, os.path.getmtime(s))
        except OSError:
            pass
    now = time.time()
    if now - last < gap:
        time.sleep(gap - (now - last))
    _last[g] = time.time()
    with open(stamp, "w") as f:
        f.write(str(_last[g]))

def cache_path(url, data=None):
    key = hashlib.sha1(((url + "|" + json.dumps(data, sort_keys=True)) if data else url).encode()).hexdigest()
    return os.path.join(CACHE, key)

def fetch(url, data=None, cache=True, timeout=120, tries=5, accept=None, ok404=True, max_delay=300):
    """GET (or POST when data is a dict). Returns text. Cached on disk by url+data."""
    path = cache_path(url, data)
    if cache and os.path.exists(path):
        STATS["cache_hits"] += 1
        with open(path, encoding="utf-8") as f:
            return f.read()
    host = urllib.parse.urlparse(url).netloc
    body = urllib.parse.urlencode(data).encode() if data else None
    delay = 30
    for attempt in range(tries):
        _wait(host, url)
        req = urllib.request.Request(url, data=body)
        req.add_header("User-Agent", UA)
        if accept:
            req.add_header("Accept", accept)
        STATS["requests"] += 1
        try:
            with urllib.request.urlopen(req, timeout=timeout) as r:
                text = r.read().decode("utf-8", "replace")
            if cache:
                tmp = path + ".tmp"
                with open(tmp, "w", encoding="utf-8") as f:
                    f.write(text)
                os.replace(tmp, path)
            return text
        except urllib.error.HTTPError as e:
            code = e.code
            if code == 404 and ok404:
                if cache:
                    with open(path, "w", encoding="utf-8") as f:
                        f.write("")
                return ""
            ra = e.headers.get("Retry-After")
            wait = delay
            if ra and ra.isdigit():
                wait = max(delay, int(ra) + 2)
            sys.stderr.write("HTTP %s on %s ... waiting %ss (attempt %d)\n" % (code, host, wait, attempt + 1))
            sys.stderr.flush()
            if code == 429:
                STATS["429"] += 1
            if code in (429, 500, 502, 503, 504) or (code == 405 and 'overpass' in host):
                time.sleep(wait)
                delay = min(delay * 2, max_delay)
                continue
            raise
        except Exception as e:
            if "overpass" in host:
                delay = 240
            sys.stderr.write("error %r on %s ... waiting %ss (attempt %d)\n" % (e, host, delay, attempt + 1))
            sys.stderr.flush()
            time.sleep(delay)
            delay = min(delay * 2, max_delay)
    raise RuntimeError("gave up: " + url[:200])

def get_json(url, **kw):
    t = fetch(url, **kw)
    return json.loads(t) if t else None

def sparql(query, **kw):
    if len(query) > 1800:
        t = fetch("https://query.wikidata.org/sparql", data={"query": query, "format": "json"}, **kw)
        return json.loads(t) if t else None
    url = "https://query.wikidata.org/sparql?format=json&query=" + urllib.parse.quote(query)
    return get_json(url, **kw)

def rows(d):
    return [{k: v["value"] for k, v in b.items()} for b in d["results"]["bindings"]]
