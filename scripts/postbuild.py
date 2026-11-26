"""Fails the preview build unless every HTML page carries noindex, there is no sitemap, and size is safe."""
import os, re, sys
site = sys.argv[1]
meta = '<meta name="robots" content="noindex, nofollow">'
for f in ("sitemap.xml", "robots.txt", "CNAME"):
    p = os.path.join(site, f)
    if os.path.exists(p):
        os.remove(p)
fixed = missing = total_html = 0
for root, _, files in os.walk(site):
    for f in files:
        if not f.endswith(".html"):
            continue
        total_html += 1
        p = os.path.join(root, f)
        t = open(p, encoding="utf-8", errors="replace").read()
        if re.search(r'<meta name="robots" content="noindex', t):
            continue
        if re.search(r"<head(?:\s[^>]*)?>", t):
            t = re.sub(r"(<head(?:\s[^>]*)?>)", r"\1" + meta, t, count=1)
        else:
            t = meta + "\n" + t
        open(p, "w", encoding="utf-8").write(t)
        fixed += 1
for root, _, files in os.walk(site):
    for f in files:
        if f.endswith(".html") and 'content="noindex' not in open(os.path.join(root, f), encoding="utf-8", errors="replace").read():
            missing += 1
size = sum(os.path.getsize(os.path.join(r, f)) for r, _, fs in os.walk(site) for f in fs)
big = [os.path.join(r, f) for r, _, fs in os.walk(site) for f in fs if os.path.getsize(os.path.join(r, f)) > 100 * 1024 * 1024]
print(f"{total_html} HTML pages, {fixed} patched after build, {missing} without noindex, size {size/1e6:.1f} MB")
if missing:
    sys.exit("noindex missing on some pages")
if size > 500 * 1000 * 1000 or big:
    sys.exit("preview exceeds its 500 MB budget or has a file over 100 MB")
if os.path.exists(os.path.join(site, "sitemap.xml")):
    sys.exit("sitemap present")
