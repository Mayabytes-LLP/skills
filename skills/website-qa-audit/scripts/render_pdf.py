#!/usr/bin/env python3
"""Print a self-contained HTML report to PDF with headless Chromium, then strip identifying metadata.

Usage: render_pdf.py report.html report.pdf [--title "Client — Document"] [--browser /path/to/chromium]

The PDF keeps only a neutral /Title. Author, Creator, Producer, dates and XMP metadata are removed,
so the file does not reveal which tool, machine or person produced it.
"""
import argparse, os, shutil, subprocess, sys, tempfile

CANDIDATES = ["chromium", "chromium-browser", "google-chrome-stable", "google-chrome", "brave", "brave-browser", "microsoft-edge"]

def find_browser(explicit):
    if explicit:
        return explicit
    for c in CANDIDATES:
        p = shutil.which(c)
        if p:
            return p
    sys.exit("No Chromium-family browser found; pass --browser")

def print_pdf(browser, html, out):
    url = "file://" + os.path.abspath(html)
    cmd = [browser, "--headless=new", "--disable-gpu", "--no-pdf-header-footer",
           "--virtual-time-budget=8000", f"--print-to-pdf={out}", url]
    r = subprocess.run(cmd, capture_output=True, text=True)
    if r.returncode != 0 or not os.path.exists(out):
        sys.exit(f"PDF print failed: {r.stderr[-800:]}")

def scrub(path, title):
    try:
        from pypdf import PdfReader, PdfWriter
        from pypdf.generic import NameObject, TextStringObject, DictionaryObject
    except ImportError:
        print("WARNING: pypdf not installed; metadata NOT scrubbed (pip install pypdf)", file=sys.stderr)
        return False
    reader = PdfReader(path)
    writer = PdfWriter(clone_from=reader)
    root = writer._root_object
    if "/Metadata" in root:
        del root["/Metadata"]  # XMP packet (CreatorTool, Producer, dates)
    info = DictionaryObject()
    if title:
        info[NameObject("/Title")] = TextStringObject(title)
    writer._info = writer._add_object(info)
    tmp = tempfile.NamedTemporaryFile(delete=False, suffix=".pdf", dir=os.path.dirname(os.path.abspath(path)))
    tmp.close()
    with open(tmp.name, "wb") as f:
        writer.write(f)
    # pypdf may re-add /Producer on write; verify and fall back to a raw patch
    check = PdfReader(tmp.name).metadata or {}
    leftover = {k: v for k, v in check.items() if k != "/Title"}
    os.replace(tmp.name, path)
    if leftover:
        print(f"WARNING: metadata still present: {leftover}", file=sys.stderr)
        return False
    return True

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html"); ap.add_argument("pdf")
    ap.add_argument("--title", default="")
    ap.add_argument("--browser", default=None)
    a = ap.parse_args()
    print_pdf(find_browser(a.browser), a.html, a.pdf)
    ok = scrub(a.pdf, a.title)
    print(f"{a.pdf}: written; metadata {'scrubbed' if ok else 'NOT fully scrubbed'}")
    sys.exit(0 if ok else 2)

if __name__ == "__main__":
    main()
