import datetime
import hashlib
import json
import os
import sys
import zipfile
from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAK = os.path.join(ROOT, "maktaba")
BOOKS = os.path.join(MAK, "books")
DOWNLOADS = os.path.join(MAK, "downloads")
AUTHOR_UR = "مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ"
AUTHOR_EN = "Mufti Syed Mukhtaruddin Shah (Rahmatullahi Alayh)"


def read_json(path):
    with open(path, "r", encoding="utf-8") as fh:
        return json.load(fh)


def write_json(path, data):
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(data, fh, ensure_ascii=False, indent=2)
        fh.write("\n")


def sync_book(slug):
    bpath = os.path.join(BOOKS, slug, "book.json")
    book = read_json(bpath)
    book["author_urdu"] = AUTHOR_UR
    book["author_english"] = AUTHOR_EN
    for key in ("description_urdu", "description_english", "subtitle_urdu", "subtitle_english"):
        if isinstance(book.get(key), str) and "دامت برکاتہم" in book[key]:
            book[key] = book[key].replace("دامت برکاتہم", "رحمۃ اللہ علیہ")
    total_bytes = 0
    text_pages = 0
    text_chars = 0
    for p in book.get("pages", []):
        rel = p.get("image") or ("pages/page-%04d.webp" % p["page_number"])
        img_path = os.path.join(BOOKS, slug, rel.replace("/", os.sep))
        if os.path.isfile(img_path):
            p["size_bytes"] = os.path.getsize(img_path)
            total_bytes += p["size_bytes"]
            try:
                with Image.open(img_path) as im:
                    p["width"], p["height"] = im.size
            except Exception:
                pass
        txt = p.get("text") or ""
        if txt.strip():
            text_pages += 1
        text_chars += len(txt)
    cover_path = os.path.join(BOOKS, slug, "cover.webp")
    cover_bytes = os.path.getsize(cover_path) if os.path.isfile(cover_path) else 0
    total_bytes += cover_bytes
    book["total_webp_bytes"] = total_bytes
    book["text_pages_count"] = text_pages
    book["text_char_count"] = text_chars
    book["generated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    write_json(bpath, book)
    return book, total_bytes, cover_bytes


def build_archive(slug, book):
    os.makedirs(DOWNLOADS, exist_ok=True)
    book_dir = os.path.join(BOOKS, slug)
    out_path = os.path.join(DOWNLOADS, slug + ".zip")
    tmp_path = out_path + ".tmp"
    files = []
    files.append(("books/%s/book.json" % slug, os.path.join(book_dir, "book.json"), True))
    ft = os.path.join(book_dir, "full_text.txt")
    if os.path.isfile(ft):
        files.append(("books/%s/full_text.txt" % slug, ft, True))
    cover = os.path.join(book_dir, "cover.webp")
    if os.path.isfile(cover):
        files.append(("books/%s/cover.webp" % slug, cover, False))
    pages_dir = os.path.join(book_dir, "pages")
    if os.path.isdir(pages_dir):
        for name in sorted(os.listdir(pages_dir)):
            if name.lower().endswith(".webp"):
                files.append(("books/%s/pages/%s" % (slug, name), os.path.join(pages_dir, name), False))
    with zipfile.ZipFile(tmp_path, "w", allowZip64=True) as zf:
        for arcname, src, compress in files:
            zi = zipfile.ZipInfo.from_file(src, arcname)
            zi.compress_type = zipfile.ZIP_DEFLATED if compress else zipfile.ZIP_STORED
            with open(src, "rb") as fh:
                zf.writestr(zi, fh.read(), compress_type=zi.compress_type, compresslevel=9 if compress else None)
    os.replace(tmp_path, out_path)
    h = hashlib.sha256()
    with open(out_path, "rb") as fh:
        for chunk in iter(lambda: fh.read(1048576), b""):
            h.update(chunk)
    return os.path.getsize(out_path), h.hexdigest()


def main():
    catalog = read_json(os.path.join(MAK, "catalog.json"))
    catalog["collection_title_urdu"] = "مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ"
    catalog["collection_title_english"] = "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)"
    catalog["generated_at"] = datetime.datetime.now(datetime.timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    total_pages = 0
    total_text_pages = 0
    total_text_chars = 0
    total_toc = 0
    total_webp = 0
    total_archive = 0
    archives = []
    for entry in catalog["books"]:
        slug = entry["slug"]
        book, webp_bytes, cover_bytes = sync_book(slug)
        entry["author_urdu"] = AUTHOR_UR
        entry["author_english"] = AUTHOR_EN
        for key in ("description_urdu", "description_english", "subtitle_urdu", "subtitle_english"):
            if isinstance(entry.get(key), str) and "دامت برکاتہم" in entry[key]:
                entry[key] = entry[key].replace("دامت برکاتہم", "رحمۃ اللہ علیہ")
        entry["page_count"] = len(book.get("pages", []))
        entry["toc_count"] = book.get("toc_count") or len(book.get("toc", []))
        entry["text_source"] = book.get("text_source")
        entry["text_pages_count"] = book["text_pages_count"]
        entry["text_char_count"] = book["text_char_count"]
        entry["total_webp_mb"] = round(webp_bytes / 1048576.0, 2)
        entry["cover_bytes"] = cover_bytes
        total_pages += entry["page_count"]
        total_text_pages += book["text_pages_count"]
        total_text_chars += book["text_char_count"]
        total_toc += entry["toc_count"]
        total_webp += webp_bytes
        print("Archiving %s ..." % slug, flush=True)
        size, digest = build_archive(slug, book)
        entry["archive"] = "downloads/%s.zip" % slug
        entry["archive_bytes"] = size
        entry["archive_sha256"] = digest
        archives.append({
            "slug": slug,
            "title_urdu": book.get("title_urdu"),
            "title_english": book.get("title_english"),
            "file": "downloads/%s.zip" % slug,
            "bytes": size,
            "sha256": digest,
            "pages": entry["page_count"]
        })
        total_archive += size
        print("  -> %.2f MB (sha256 %s...)" % (size / 1048576.0, digest[:12]), flush=True)
    catalog["total_books"] = len(catalog["books"])
    catalog["total_pages"] = total_pages
    catalog["total_text_pages"] = total_text_pages
    catalog["total_text_chars"] = total_text_chars
    catalog["total_toc_entries"] = total_toc
    catalog["total_webp_mb"] = round(total_webp / 1048576.0, 2)
    catalog["total_archive_mb"] = round(total_archive / 1048576.0, 2)
    catalog["default_book_slug"] = catalog["books"][0]["slug"]
    catalog["archives"] = archives
    write_json(os.path.join(MAK, "catalog.json"), catalog)
    print("TOTAL: %d books, %d pages, %d text pages, %d chars, %d toc, webp %.2f MB, archives %.2f MB" % (
        catalog["total_books"], total_pages, total_text_pages, total_text_chars, total_toc,
        total_webp / 1048576.0, total_archive / 1048576.0), flush=True)


if __name__ == "__main__":
    main()
