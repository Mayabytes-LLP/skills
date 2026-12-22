#!/usr/bin/env python3
"""Check a research report: links, leftover {{placeholders}}, external assets.

Usage: check_report.py report.html|report.md
Exit 1 if a link is dead, a placeholder remains or an HTML asset is external.
Blocked or unreachable links are reported for a manual check and do not fail.
Only fetches public http(s) hosts.
"""
import concurrent.futures
import html
import ipaddress
import re
import socket
import sys
import urllib.error
import urllib.parse
import urllib.request


def is_public(url):
    host = urllib.parse.urlsplit(url).hostname
    if not host:
        return False
    try:
        infos = socket.getaddrinfo(host, None)
    except OSError:
        return True  # let the request report the failure
    return all(ipaddress.ip_address(i[4][0].split("%")[0]).is_global for i in infos)


class PublicOnly(urllib.request.HTTPRedirectHandler):
    def redirect_request(self, req, fp, code, msg, headers, newurl):
        if not is_public(newurl):
            raise urllib.error.URLError("redirect to non-public host")
        return super().redirect_request(req, fp, code, msg, headers, newurl)


OPENER = urllib.request.build_opener(PublicOnly)


def check(url):
    try:
        if not is_public(url):
            return "MANUAL", "non-public host, not fetched"
        req = urllib.request.Request(url, headers={"User-Agent": "link-check/1.0"})
        with OPENER.open(req, timeout=20) as res:
            return "OK", str(res.status)
    except urllib.error.HTTPError as e:
        return ("DEAD" if e.code in (404, 410) else "MANUAL"), str(e.code)
    except Exception as e:  # DNS, TLS, timeout
        return "MANUAL", str(getattr(e, "reason", e))


def find_urls(text):
    urls = set()
    for raw in re.findall(r"https?://[^\s\"'<>`\]]+", text):
        url = html.unescape(raw).rstrip(".,;:*")
        while url.endswith(")") and url.count(")") > url.count("("):
            url = url[:-1].rstrip(".,;:*")
        urls.add(url)
    return sorted(urls)


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    path = sys.argv[1]
    with open(path, encoding="utf-8") as f:
        text = f.read()
    failed = False

    for name in sorted(set(re.findall(r"\{\{[A-Z_ ]+\}\}", text))):
        print("PLACEHOLDER", name)
        failed = True

    if path.lower().endswith((".html", ".htm")):
        assets = re.findall(
            r"""(?:<(?:script|img|iframe|source|video|audio)\b[^>]*?\ssrc\s*=\s*["']?|<link\b[^>]*?\shref\s*=\s*["']?|@import\s+(?:url\()?\s*["']?|url\(\s*["']?)((?:https?:)?//[^"')\s>]+)""",
            text, re.I)
        for url in sorted(set(assets)):
            print("EXTERNAL ASSET", url)
            failed = True

    urls = [u for u in find_urls(text) if "{{" not in u]
    with concurrent.futures.ThreadPoolExecutor(8) as pool:
        for url, (state, detail) in zip(urls, pool.map(check, urls)):
            print(state, detail, url)
            failed |= state == "DEAD"
    print(f"{len(urls)} links checked")
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
