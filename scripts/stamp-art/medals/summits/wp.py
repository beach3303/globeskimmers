"""Small MediaWiki API helpers (any language edition). Copied from the sister job, lightly adapted."""
import urllib.parse, json
from polite import get_json

def api(lang, params, cache=True):
    host = "%s.wikipedia.org" % lang
    params = dict(params)
    params.setdefault("format", "json")
    params.setdefault("formatversion", "2")
    url = "https://%s/w/api.php?%s" % (host, urllib.parse.urlencode(params))
    return get_json(url, cache=cache)
