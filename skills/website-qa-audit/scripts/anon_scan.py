#!/usr/bin/env python3
"""Scan report files for anything that identifies who made them, where, or with what.

Usage: anon_scan.py FILE [FILE ...] [--deny TERM ...] [--allow TERM ...]

FILE: .html/.htm/.md/.txt/.pdf. For PDFs, both text and metadata are checked.
--deny: extra terms that must not appear (tester/agency names, ticket keys, tracker hosts, handles).
--allow: terms to ignore when they match (the client's own domain/emails, product names like "Windows Server").
Exit code 1 if anything is found; review each hit — some are legitimate product names.
"""
import argparse, base64, glob, html, os, re, shutil, subprocess, sys, tempfile

PATTERNS = {
    "email": r"[\w.+-]+@[\w-]+(?:\.[\w-]+)+",
    "timezone/offset": r"\b(?:Asia|Europe|America|Africa|Australia|Pacific|Atlantic|Indian)/[A-Z][A-Za-z_]+|\d{1,2}[:.]\d{2}\s*(?:[ap]\.?m\.?\s*)?\(?(?:PKT|IST|CET|CEST|EET|EEST|BST|EST|EDT|CST|CDT|PST|PDT|GST|AEST|AEDT|JST|SGT|WIB|NZDT|NZST)\b|\b(?:PKT|CEST|EEST|AEST|AEDT|NZDT|NZST)\b|UTC\s?[+-]\s?\d{1,2}|GMT\s?[+-]\s?\d{1,2}|\blocal time\b",
    "browser/os": r"\b(?:Google Chrome|Chrome|Chromium|Firefox|Safari|Microsoft Edge|Brave|Opera|Vivaldi|Windows (?:7|8|10|11)\b|Windows desktop|macOS|Mac OS|Ubuntu|Linux|Arch Linux|user[- ]agent|Mozilla/5\.0)\b",
    "automation/ai": r"\b(?:Claude|Anthropic|ChatGPT|GPT-?\d|OpenAI|Gemini|Copilot agent|AI agent|subagent|sub-agent|LLM|Playwright|Puppeteer|Selenium|WebDriver|MCP|browse extension|headless|workflow agent)\b",
    "tracker/marketplace": r"\b(?:Jira|Atlassian|atlassian\.net|Confluence|Linear|Asana|Trello|ClickUp|monday\.com|Upwork|Fiverr|Freelancer\.com|Toptal|Slack|Teams chat)\b|focusedCommentId|/browse/[A-Z]+-\d+",
    "ticket key": r"\b[A-Z][A-Z0-9]{1,9}-\d{3,}\b",
    "local path": r"(?:/home/|/Users/|/tmp/|C:\\Users\\|file://)[^\s\"'<>]*",
    "ip address": r"\b(?:\d{1,3}\.){3}\d{1,3}\b",
    "geo detection": r"(?:detected|based on your time ?zone|your location|geolocat\w*)",
    "authorship": r"\b(?:prepared by|written by|tested by|author|reviewer|on behalf of|our agency|freelancer)\b",
    "credential": r"\b(?:password|passwd|pass:|api[_-]?key|secret|bearer)\b",
}

def read(path):
    if path.lower().endswith(".pdf"):
        txt = subprocess.run(["pdftotext", "-layout", path, "-"], capture_output=True, text=True).stdout
        meta = ""
        try:
            from pypdf import PdfReader
            r = PdfReader(path)
            meta = "\n".join(f"META {k}: {v}" for k, v in (r.metadata or {}).items())
            if "/Metadata" in r.trailer["/Root"]:
                meta += "\nMETA XMP packet present"
        except Exception as e:
            meta = f"META (could not read: {e})"
        return txt + "\n" + meta
    raw = open(path, encoding="utf-8", errors="replace").read()
    if path.lower().endswith((".html", ".htm")):
        raw = re.sub(r"data:[a-z/+]+;base64,[A-Za-z0-9+/=]+", "data:…", raw)
        attrs = " ".join(re.findall(r'(?:alt|title|content|href|src)="([^"]*)"', raw))
        raw = re.sub(r"<style[\s\S]*?</style>|<script[\s\S]*?</script>", " ", raw)
        raw = html.unescape(re.sub(r"<[^>]+>", " ", raw)) + "\n" + attrs
    return raw

def image_texts(path, tmpdir):
    """Yield (label, ocr_text) for every image embedded in an HTML data URI or a PDF."""
    paths = []
    if path.lower().endswith(".pdf"):
        if shutil.which("pdfimages"):
            subprocess.run(["pdfimages", "-png", path, os.path.join(tmpdir, "img")], capture_output=True)
            paths = sorted(glob.glob(os.path.join(tmpdir, "img*.png")))
    elif path.lower().endswith((".html", ".htm")):
        raw = open(path, encoding="utf-8", errors="replace").read()
        for i, m in enumerate(re.finditer(r"data:image/(png|jpe?g|webp|gif);base64,([A-Za-z0-9+/=]+)", raw)):
            p = os.path.join(tmpdir, f"html{i:03d}.{m.group(1).replace('jpeg','jpg')}")
            with open(p, "wb") as f:
                f.write(base64.b64decode(m.group(2)))
            paths.append(p)
    if not paths:
        return None, []
    if not shutil.which("tesseract"):
        return len(paths), None
    out = []
    for p in paths:
        t = subprocess.run(["tesseract", p, "-", "--psm", "3"], capture_output=True, text=True).stdout
        out.append((os.path.basename(p), t))
    return len(paths), out

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("files", nargs="+")
    ap.add_argument("--deny", nargs="*", default=[])
    ap.add_argument("--allow", nargs="*", default=[])
    ap.add_argument("--no-images", action="store_true", help="skip OCR of embedded screenshots (not recommended)")
    a = ap.parse_args()
    pats = dict(PATTERNS)
    for t in a.deny:
        if t.strip():
            pats[f"deny:{t}"] = re.escape(t)
    allow = [t.lower() for t in a.allow if t.strip()]
    total = 0
    for f in a.files:
        text = read(f)
        for line_no, line in enumerate(text.splitlines(), 1):
            if line.startswith("META ") and not re.search(r"/Title", line):
                print(f"{f}:{line_no}: [pdf metadata] {line[5:200]}"); total += 1; continue
            for cat, p in pats.items():
                for m in re.finditer(p, line, flags=re.I if cat.startswith("deny") or cat in ("authorship","credential","geo detection") else 0):
                    ctx = line[max(0, m.start()-60): m.end()+60].strip()
                    if any(al in ctx.lower() for al in allow):
                        continue
                    print(f"{f}:{line_no}: [{cat}] {m.group(0)!r} … {ctx}")
                    total += 1
        if not a.no_images:
            with tempfile.TemporaryDirectory() as td:
                n, texts = image_texts(f, td)
                if n and texts is None:
                    print(f"{f}: {n} image(s) NOT scanned (tesseract missing) - check each visually for time-zone, region, account or browser text")
                    total += 1
                for label, t in (texts or []):
                    for line in t.splitlines():
                        for cat, p in pats.items():
                            if cat in ("ip address", "ticket key"):
                                continue  # OCR noise
                            for m in re.finditer(p, line, flags=re.I if cat.startswith("deny") or cat in ("authorship","credential","geo detection") else 0):
                                if any(al in line.lower() for al in allow):
                                    continue
                                print(f"{f} [image {label}]: [{cat}] {m.group(0)!r} … {line.strip()[:160]}")
                                total += 1
    print(f"\n{total} potential leak(s). Fix each, or confirm it is a legitimate product/page name.")
    sys.exit(1 if total else 0)

if __name__ == "__main__":
    main()
