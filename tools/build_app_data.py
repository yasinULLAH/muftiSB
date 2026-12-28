import base64
import io
import json
import os
import re
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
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


def main():
    with open(INDEX, "r", encoding="utf-8") as fh:
        html = fh.read()
    m = re.search(r"const APP_DATA = (\{.*\});\n", html)
    if not m:
        raise SystemExit("APP_DATA not found")
    old = json.loads(m.group(1))
    catalog = read_json(os.path.join(MAK, "catalog.json"))
    books = []
    covers = {}
    for entry in catalog["books"]:
        b = {k: entry.get(k) for k in BOOK_FIELDS}
        books.append(b)
        cover_path = os.path.join(MAK, "books", entry["slug"], "cover.webp")
        if os.path.isfile(cover_path):
            covers[entry["slug"]] = make_cover_data_uri(cover_path)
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
        "toc": old.get("toc", []),
        "samples": old.get("samples", {})
    }
    payload = json.dumps(new_data, ensure_ascii=False, separators=(",", ":"))
    new_line = "    const APP_DATA = " + payload + ";\n"
    html = html[:m.start()] + new_line + html[m.end():]
    with open(INDEX, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(html)
    print("APP_DATA rebuilt: %d chars (%d books, %d covers, %d toc, %d samples)" % (
        len(payload), len(books), len(covers), len(new_data["toc"]), sum(len(v) for v in new_data["samples"].values())))


if __name__ == "__main__":
    main()
