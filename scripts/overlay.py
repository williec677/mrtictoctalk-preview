"""Preview only overlay. Edits the throwaway build copy in the runner, never the source repo."""
import os, re, sys, glob, yaml
src, baseurl = sys.argv[1], sys.argv[2]
cfg_path = os.path.join(src, "_config.yml")
cfg = yaml.safe_load(open(cfg_path, encoding="utf-8"))
cfg["baseurl"] = baseurl
cfg["url"] = "https://mrtictoctalk.com"
cfg["preview"] = True
cfg["plugins"] = [p for p in cfg.get("plugins", []) if p != "jekyll-sitemap"]   # no sitemap in the preview
ex = list(cfg.get("exclude", []))
for item in ["assets/social", "CNAME", "robots.txt"]:
    if item not in ex:
        ex.append(item)
for f in os.listdir(src):            # IndexNow key file and search engine verification files stay production only
    if re.fullmatch(r"[0-9a-f]{32}\.txt", f) or re.fullmatch(r"google[0-9a-f]+\.html", f) or re.fullmatch(r"BingSiteAuth\.xml", f):
        ex.append(f)
cfg["exclude"] = ex
# Analytics, ads and newsletter IDs stay off in the preview so it never pollutes production data.
if isinstance(cfg.get("analytics"), dict):
    for k in cfg["analytics"]:
        cfg["analytics"][k] = ""
if isinstance(cfg.get("adsense"), dict):
    cfg["adsense"]["publisher_id"] = ""
yaml.safe_dump(cfg, open(cfg_path, "w", encoding="utf-8"), sort_keys=False, allow_unicode=True)

meta = '<meta name="robots" content="noindex, nofollow">'
for lay in glob.glob(os.path.join(src, "_layouts", "*.html")):
    t = open(lay, encoding="utf-8").read()
    if re.search(r"<head(\s[^>]*)?>", t) and meta not in t:
        t = re.sub(r"(<head(?:\s[^>]*)?>)", r"\1\n  " + meta, t, count=1)
        open(lay, "w", encoding="utf-8").write(t)

# Root relative Markdown links in posts would leave the preview; point them at the preview baseurl.
n = 0
for p in glob.glob(os.path.join(src, "_posts", "*.md")):
    t = open(p, encoding="utf-8").read()
    t2, k = re.subn(r"\]\(/(?!/)", "]({{ site.baseurl }}/", t)
    t2, k2 = re.subn(r'((?:href|src)=")/(?!/)', r"\1{{ site.baseurl }}/", t2)
    k += k2
    t2, k3 = re.subn(r'(\]\(|href=")(\{%-?\s*post_url)', r"\1{{ site.baseurl }}\2", t2)   # Jekyll 3 post_url omits baseurl
    k += k3
    if k:
        n += k
        open(p, "w", encoding="utf-8").write(t2)
print(f"overlay applied: baseurl={baseurl}, sitemap off, {len(ex)} excludes, {n} post links rebased")
