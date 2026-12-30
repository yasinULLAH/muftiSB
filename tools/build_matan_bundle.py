import gzip
import json
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
BOOKS_DIR = os.path.join(MAK, "books")
OUT_GZ = os.path.join(MAK, "matan_index.json.gz")


def main():
    bundle = {}
    total_pages = 0
    total_chars = 0
    slugs = sorted(d for d in os.listdir(BOOKS_DIR) if os.path.isdir(os.path.join(BOOKS_DIR, d)))
    for slug in slugs:
        bp = os.path.join(BOOKS_DIR, slug, "book.json")
        if not os.path.isfile(bp):
            continue
        book = json.load(open(bp, encoding="utf-8"))
        rows = []
        for p in book.get("pages", []):
            txt = (p.get("text") or "").strip()
            if not txt:
                continue
            rows.append([int(p.get("page_number") or 0), p.get("printed_page") or "", txt])
            total_pages += 1
            total_chars += len(txt)
        bundle[slug] = rows
    raw = json.dumps({"v": 1, "books": bundle}, ensure_ascii=False, separators=(",", ":")).encode("utf-8")
    gz = gzip.compress(raw, compresslevel=9)
    with open(OUT_GZ, "wb") as fh:
        fh.write(gz)
    print(f"books={len(bundle)} pages={total_pages} chars={total_chars} raw={len(raw)/1048576:.2f} MB gz={len(gz)/1048576:.2f} MB gz_bytes={len(gz)}")


if __name__ == "__main__":
    main()
