import os
import re
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(ROOT, "fonts")
CSS_URL = (
    "https://fonts.googleapis.com/css2?family=Amiri:wght@400;700"
    "&family=Gulzar&family=Inter:wght@400;500;600;700"
    "&family=Lateef:wght@400;600;700"
    "&family=Noto+Naskh+Arabic:wght@400;600;700"
    "&family=Noto+Nastaliq+Urdu:wght@400;700"
    "&family=Scheherazade+New:wght@400;700&display=swap"
)
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
KEEP_SUBSETS = {"arabic", "latin"}


def main():
    os.makedirs(OUT, exist_ok=True)
    req = urllib.request.Request(CSS_URL, headers={"User-Agent": UA})
    css = urllib.request.urlopen(req, timeout=60).read().decode("utf-8")
    blocks = re.findall(r"/\*\s*([a-z-]+)\s*\*/\s*(@font-face\s*\{.*?\})", css, re.S)
    out_css = []
    seen = {}
    total = 0
    for subset, block in blocks:
        if subset not in KEEP_SUBSETS:
            continue
        fam = re.search(r"font-family:\s*'([^']+)'", block)
        weight = re.search(r"font-weight:\s*([^;]+);", block)
        url = re.search(r"url\((https://[^)]+)\)", block)
        if not (fam and weight and url):
            continue
        family = fam.group(1)
        fname = re.sub(r"[^a-z0-9]+", "-", (family + "-" + subset + "-" + weight.group(1)).lower()).strip("-")
        fname = re.sub(r"-+", "-", fname) + ".woff2"
        path = os.path.join(OUT, fname)
        if not os.path.exists(path):
            r = urllib.request.Request(url.group(1), headers={"User-Agent": UA})
            data = urllib.request.urlopen(r, timeout=60).read()
            with open(path, "wb") as fh:
                fh.write(data)
        size = os.path.getsize(path)
        total += size
        block = block.replace(url.group(1), "./" + fname)
        out_css.append(block)
        seen[fname] = size
    with open(os.path.join(OUT, "fonts.css"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(out_css) + "\n")
    print("Wrote %d font files (%.2f MB) + fonts.css" % (len(seen), total / 1048576))


if __name__ == "__main__":
    main()
