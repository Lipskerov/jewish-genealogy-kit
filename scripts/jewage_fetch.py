#!/usr/bin/env python3
"""Fetch a jewage.org page, passing the Sucuri CloudProxy JS challenge.

Usage:  python3 scripts/jewage_fetch.py <URL> [out.html]
The challenge returns JS that sets cookie sucuri_cloudproxy_uuid_<id>=<hex> and reloads.
The script decodes the base64 payload, extracts the cookie and repeats the request (up to 6 times).
Be polite: the crawler caches pages and waits 1 s between requests.
"""
import base64, re, sys, urllib.request, http.cookiejar

UA = ("Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 "
      "(KHTML, like Gecko) Chrome/126.0 Safari/537.36")


def solve(payload_b64: str):
    """Return (cookie_name, cookie_value) from the base64 payload."""
    js = base64.b64decode(payload_b64).decode()
    def concat(expr):
        parts = re.findall(r"String\.fromCharCode\((\d+)\)|'([^']*)'|\"([^\"]*)\"", expr)
        return "".join(chr(int(a)) if a else (b or c) for a, b, c in parts)
    val = concat(js.split(";", 1)[0].split("=", 1)[1])
    cookie_expr = js.split("document.cookie=", 1)[1].split('"="')[0]
    return concat(cookie_expr), val


class _NoRedirect(urllib.request.HTTPRedirectHandler):
    """The challenge comes as the body of a 307 — do not follow, read the body."""
    def http_error_307(self, req, fp, code, msg, headers):
        return fp
    http_error_302 = http_error_303 = http_error_301 = http_error_307


def fetch(url: str, tries: int = 6) -> str:
    jar = http.cookiejar.CookieJar()
    opener = urllib.request.build_opener(
        urllib.request.HTTPCookieProcessor(jar), _NoRedirect())
    opener.addheaders = [("User-Agent", UA), ("Accept-Language", "ru,en;q=0.8")]
    cookies = {}
    for _ in range(tries):
        req = urllib.request.Request(url)
        if cookies:
            req.add_header("Cookie", "; ".join(f"{k}={v}" for k, v in cookies.items()))
        html = opener.open(req, timeout=45).read().decode("utf-8", "replace")
        m = re.search(r"S='([^']+)'", html)
        if not m or "sucuri" not in html:
            return html
        name, val = solve(m.group(1))
        cookies[name] = val
    raise RuntimeError("Could not pass the Sucuri challenge")


if __name__ == "__main__":
    url = sys.argv[1]
    out = sys.argv[2] if len(sys.argv) > 2 else None
    html = fetch(url)
    if out:
        open(out, "w").write(html)
        print(f"OK {len(html)} bytes -> {out}")
    else:
        print(html)
