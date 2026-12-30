import base64
import io
import json
import os
import re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
OUT_JS = os.path.join(ROOT, "app_data.js")
INDEX = os.path.join(ROOT, "index.html")
BOOK_FIELDS = [
    "slug", "title_urdu", "title_english", "title_arabic", "title_roman_urdu",
    "subtitle_urdu", "subtitle_english", "author_urdu", "author_english",
    "publisher", "language", "direction", "category", "description_urdu",
    "description_english", "page_count", "page_offset", "toc_count",
    "text_source", "text_pages_count", "text_char_count", "total_webp_mb",
    "cover_image", "archive", "archive_bytes", "archive_sha256", "source_url"
]


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def make_cover_data_uri(path):
    with Image.open(path) as im:
        im.load()
        if im.mode not in ("RGB", "RGBA"):
            im = im.convert("RGB")
        w, h = im.size
        if w > 180:
            nh = max(1, round(h * 180 / float(w)))
            im = im.resize((180, nh), Image.Resampling.LANCZOS)
        buf = io.BytesIO()
        im.save(buf, "WEBP", quality=52, method=6)
        return "data:image/webp;base64," + base64.b64encode(buf.getvalue()).decode("ascii")


def pick_samples(book_data, count=5):
    pages = book_data.get("pages") or []
    candidates = [p for p in pages if len((p.get("text") or "").strip()) >= 250]
    if not candidates:
        candidates = [p for p in pages if (p.get("text") or "").strip()]
    if not candidates:
        return []
    step = max(1, len(candidates) // count)
    picked = candidates[::step][:count]
    return [
        {
            "page": p["page_number"],
            "printed_page": p.get("printed_page"),
            "text": (p.get("text") or "").strip()[:1400],
        }
        for p in picked
    ]


def main():
    catalog = read_json(os.path.join(MAK, "catalog.json"))
    toc_index = read_json(os.path.join(MAK, "toc_index.json"))
    books = []
    covers = {}
    samples = {}
    for entry in catalog["books"]:
        slug = entry["slug"]
        b = {k: entry.get(k) for k in BOOK_FIELDS}
        books.append(b)
        cover_path = os.path.join(MAK, "books", slug, "cover.webp")
        if os.path.isfile(cover_path):
            covers[slug] = make_cover_data_uri(cover_path)
        book_path = os.path.join(MAK, "books", slug, "book.json")
        if os.path.isfile(book_path):
            samples[slug] = pick_samples(read_json(book_path), 5)

    toc_tuples = [
        [
            e["book_slug"],
            e["toc_id"],
            int(e.get("level") or 1),
            e.get("type") or "chapter",
            e.get("printed_page"),
            e.get("pdf_page"),
            e.get("title_urdu") or "",
            e.get("title_english") or "",
            e.get("title_arabic") or "",
            e.get("title_roman_urdu") or "",
        ]
        for e in toc_index.get("entries", [])
    ]

    syn_path = os.path.join(MAK, "search_synonyms.json")
    synonyms = read_json(syn_path) if os.path.isfile(syn_path) else []

    ext_path = os.path.join(MAK, "extra_toc_index.json")
    ext_entries = read_json(ext_path).get("entries", []) if os.path.isfile(ext_path) else []
    extra_toc_tuples = [
        [
            e["book_slug"],
            e["toc_id"],
            int(e.get("level") or 2),
            e.get("type") or "index",
            e.get("printed_page"),
            e.get("pdf_page"),
            e.get("title_urdu") or "",
            "",
            "",
            "",
        ]
        for e in ext_entries
    ]

    meta = {
        "title_urdu": catalog.get("collection_title_urdu"),
        "title_english": catalog.get("collection_title_english"),
        "title_arabic": catalog.get("collection_title_arabic"),
        "generated_at": catalog.get("generated_at"),
        "total_books": catalog.get("total_books"),
        "total_pages": catalog.get("total_pages"),
        "total_text_pages": catalog.get("total_text_pages"),
        "total_text_chars": catalog.get("total_text_chars"),
        "total_toc_entries": catalog.get("total_toc_entries"),
        "total_webp_mb": catalog.get("total_webp_mb"),
        "total_archive_mb": catalog.get("total_archive_mb"),
        "default_book_slug": catalog.get("default_book_slug") or (books[0]["slug"] if books else None),
        "source_collection_url": catalog.get("source_collection_url"),
        "schema_version": catalog.get("schema_version"),
        "toc_languages": catalog.get("toc_languages")
    }
    new_data = {
        "meta": meta,
        "books": books,
        "covers": covers,
        "toc": toc_tuples,
        "extra_toc": extra_toc_tuples,
        "synonyms": synonyms,
        "samples": samples
    }
    payload = json.dumps(new_data, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/")
    js = "window.__APP_DATA__=" + payload + ";if(window.__appDataReady)window.__appDataReady();\n"
    with open(OUT_JS, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(js)
    size_bytes = os.path.getsize(OUT_JS)
    print(f"app_data.js built: {size_bytes} bytes ({size_bytes/1024:.1f} KB, {len(books)} books, {len(covers)} covers, {len(toc_tuples)} toc, {len(extra_toc_tuples)} extra_toc, {len(synonyms)} syn_groups, {sum(len(v) for v in samples.values())} samples)")

    if os.path.isfile(INDEX):
        html = open(INDEX, encoding="utf-8").read()
        patched = re.sub(r"(var TOTAL = )\d+(;)", rf"\g<1>{size_bytes}\2", html, count=1)
        gz_path = os.path.join(MAK, "matan_index.json.gz")
        if os.path.isfile(gz_path):
            gz_bytes = os.path.getsize(gz_path)
            patched = re.sub(r"(parseInt\(res\.headers\.get\('Content-Length'\) \|\| '0', 10\) \|\| )\d+", rf"\g<1>{gz_bytes}", patched, count=1)
        if patched != html:
            with open(INDEX, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(patched)
            print(f"Updated TOTAL={size_bytes} in index.html")


if __name__ == "__main__":
    main()
