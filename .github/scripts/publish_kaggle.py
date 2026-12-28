#!/usr/bin/env python3
import argparse
import hashlib
import json
import os
import shutil
import subprocess
import sys
import tempfile
import time
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
MAKTABA = ROOT / "maktaba"
MANIFEST_PATH = ROOT / ".github" / "kaggle" / "manifest.json"
TERMS_PATH = ROOT / ".github" / "kaggle" / "DATA_TERMS.md"
COVER_CANDIDATES = [ROOT / ".github" / "social-preview.png", ROOT / "logo.png"]
DATASET_SLUG = "maktaba-hazrat-mufti-syed-mukhtaruddin-shah"
DEFAULT_USERNAME = "yasinullah"
DATASET_TITLE = "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah"
DATASET_SUBTITLE = "19 Books, 3,627 WebP Pages, 6.16M Unicode Chars, 4-Language TOC"
REPO_URL = "https://github.com/yasinULLAH/muftiSB"
APP_URL = "https://yasinullah.github.io/muftiSB/"
HOSTED_DATA_URL = "https://yasinullah.github.io/muftiSB/maktaba"
HASH_CHUNK = 4 * 1024 * 1024
KEYWORDS = [
    "religion and belief systems",
    "languages",
    "education",
    "nlp",
    "text",
    "json",
    "translation",
    "arabic",
    "urdu",
    "english",
    "multilingual",
]


def say(message):
    print(message, flush=True)


def human_size(num):
    value = float(num)
    for unit in ("B", "KB", "MB", "GB"):
        if value < 1024 or unit == "GB":
            return ("%d %s" % (value, unit)) if unit == "B" else ("%.2f %s" % (value, unit))
        value /= 1024.0
    return "%.2f GB" % value


def sha256_file(path):
    digest = hashlib.sha256()
    with open(path, "rb") as handle:
        while True:
            block = handle.read(HASH_CHUNK)
            if not block:
                break
            digest.update(block)
    return digest.hexdigest()


def load_json(path, default):
    if not path.is_file():
        return default
    with open(path, "r", encoding="utf-8") as handle:
        return json.load(handle)


def save_json_atomic(path, payload):
    path.parent.mkdir(parents=True, exist_ok=True)
    tmp = path.with_suffix(path.suffix + ".tmp")
    with open(tmp, "w", encoding="utf-8", newline="\n") as handle:
        json.dump(payload, handle, indent=2, ensure_ascii=False)
        handle.write("\n")
    os.replace(tmp, path)


def link_or_copy(src, dst):
    dst.parent.mkdir(parents=True, exist_ok=True)
    if dst.exists():
        dst.unlink()
    try:
        os.link(src, dst)
    except OSError:
        shutil.copy2(src, dst)


def walk_files(path):
    for dirpath, dirnames, filenames in os.walk(path):
        dirnames.sort()
        for name in sorted(filenames):
            if name.startswith("."):
                continue
            yield Path(dirpath) / name


def resolve_username():
    env_user = os.environ.get("KAGGLE_USERNAME", "").strip()
    if env_user:
        return env_user
    home = Path.home() / ".kaggle"
    for fname in ("credentials.json", "kaggle.json"):
        data = load_json(home / fname, {})
        user = str(data.get("username", "")).strip()
        if user:
            return user
    return DEFAULT_USERNAME


def catalog_stats(catalog):
    books = catalog.get("books", [])
    return {
        "books": int(catalog.get("total_books") or len(books)),
        "pages": int(catalog.get("total_pages") or 0),
        "text_pages": int(catalog.get("total_text_pages") or 0),
        "text_chars": int(catalog.get("total_text_chars") or 0),
        "toc": int(catalog.get("total_toc_entries") or 0),
        "webp_mb": float(catalog.get("total_webp_mb") or 0),
    }


def build_description(stats, file_count, total_bytes):
    chars_m = "%.2fM" % (stats["text_chars"] / 1000000.0)
    toc_label = "4-Language TOC" if stats["toc"] else "TOC"
    return """# Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)

Production-ready digital library dataset containing **{books} verified books**, **{pages} optimized WebP page scans**, **{text_pages} pages of full Unicode text ({text_chars} characters)** and **{toc} Table of Contents headings** translated into **Urdu, English, Arabic and Roman Urdu**.

## Key Numbers

| Metric | Value |
| --- | ---: |
| Books | {books} |
| WebP page scans | {pages} |
| Unicode text pages | {text_pages} |
| Unicode text characters | {text_chars} |
| Table of Contents headings | {toc} |
| WebP payload size | {webp_mb:.2f} MB |
| Data files in this package | {file_count} |
| Uncompressed data size | {total_size} |

## Contents

```text
maktaba/
  catalog.json                  Master catalog: titles, categories, stats, paths, archives metadata
  toc_index.json                Searchable index of all TOC headings in 4 languages
  README.md                     Dataset schema and integration guide
  books/<slug>/
    book.json                   Metadata, 4-language TOC, headings_by_page, per-page Unicode text
    full_text.txt               Page-marked plain Unicode text export of the whole book
    cover.webp                  Optimized cover image
    pages/page-0001.webp ...    Optimized WebP page scans
README.md                       Dataset overview, contents and usage
DATA_TERMS.md                   Attribution, license and non-commercial use terms
```

## Schema Highlights

- `maktaba/catalog.json` lists every book with 4-language titles, subtitles, descriptions, author, category, page counts, text statistics, relative paths and SHA-256 archive metadata.
- `maktaba/toc_index.json` contains all TOC headings with `title_urdu`, `title_english`, `title_arabic` and pure-ASCII `title_roman_urdu` for cross-script search.
- `maktaba/books/<slug>/book.json` contains full book metadata, the 4-language TOC, `headings_by_page`, and the per-page Unicode text array.
- `maktaba/books/<slug>/pages/page-XXXX.webp` holds the scanned pages as optimized WebP images.
- `maktaba/books/<slug>/full_text.txt` is a clean, page-marked plain Unicode text export of the complete book.

## Intended Uses

- Islamic digital libraries, reader apps, offline-first PWA/Android/desktop applications
- Multilingual (Urdu, English, Arabic, Roman Urdu) search and full-text search engines
- OCR/text extraction and conversion research, Islamic NLP and RAG pipelines
- Scholarly study, citation, teaching and da'wah projects

## Attribution & License

- Compilation, OCR/text extraction, TOC translations, documentation and dataset structure are released under **CC BY-NC-SA 4.0**.
- Original books, scanned pages, texts and scholarly works remain the property of their respective authors, translators, publishers and rights holders. They are included for free, non-commercial educational and research use only.
- See `DATA_TERMS.md` for full terms and attribution details.

## Links

- **Live Web App (GitHub Pages):** {app_url}
- **GitHub Repository:** {repo_url}
- **Hosted Dataset Base URL:** {hosted_data_url}

## Package Statistics

- **Data files in this package:** {file_count:,}
- **Uncompressed data size:** {total_size}
- **Generated by:** `.github/scripts/publish_kaggle.py` on GitHub Actions
""".format(
        books=stats["books"],
        pages=stats["pages"],
        text_pages=stats["text_pages"],
        text_chars="{:,}".format(stats["text_chars"]),
        toc=stats["toc"],
        webp_mb=stats["webp_mb"],
        file_count=file_count,
        total_size=human_size(total_bytes),
        app_url=APP_URL,
        repo_url=REPO_URL,
        hosted_data_url=HOSTED_DATA_URL,
    )


def stage_dataset(stage_dir, username):
    if stage_dir.exists():
        shutil.rmtree(stage_dir)
    stage_dir.mkdir(parents=True, exist_ok=True)
    catalog = load_json(MAKTABA / "catalog.json", None)
    if not catalog:
        raise FileNotFoundError("Missing maktaba/catalog.json")
    for rel in ("catalog.json", "toc_index.json", "README.md"):
        src = MAKTABA / rel
        if not src.is_file():
            raise FileNotFoundError("Missing required data file: maktaba/%s" % rel)
        link_or_copy(src, stage_dir / "maktaba" / rel)
    books_dir = MAKTABA / "books"
    if not books_dir.is_dir():
        raise FileNotFoundError("Missing maktaba/books directory")
    data_files = 0
    data_bytes = 0
    for rel in ("catalog.json", "toc_index.json", "README.md"):
        p = stage_dir / "maktaba" / rel
        data_files += 1
        data_bytes += p.stat().st_size
    for book_dir in sorted(p for p in books_dir.iterdir() if p.is_dir()):
        for src in walk_files(book_dir):
            rel = src.relative_to(books_dir)
            dst = stage_dir / "maktaba" / "books" / rel
            link_or_copy(src, dst)
            data_files += 1
            data_bytes += src.stat().st_size
    stats = catalog_stats(catalog)
    description = build_description(stats, data_files, data_bytes)
    with open(stage_dir / "README.md", "w", encoding="utf-8", newline="\n") as handle:
        handle.write(description)
    if TERMS_PATH.is_file():
        shutil.copy2(TERMS_PATH, stage_dir / "DATA_TERMS.md")
    cover = next((p for p in COVER_CANDIDATES if p.is_file()), None)
    if cover:
        shutil.copy2(cover, stage_dir / "dataset-cover-image.png")
    metadata = {
        "title": DATASET_TITLE,
        "id": "%s/%s" % (username, DATASET_SLUG),
        "subtitle": DATASET_SUBTITLE,
        "description": description,
        "isPrivate": False,
        "licenses": [{"name": "CC-BY-NC-SA-4.0"}],
        "keywords": KEYWORDS,
        "expectedUpdateFrequency": "monthly",
        "userSpecifiedSources": "%s\n%s" % (REPO_URL, APP_URL),
    }
    if cover:
        metadata["image"] = "dataset-cover-image.png"
    resources = [
        {"path": "maktaba/catalog.json", "description": "Master catalog of all books, categories, 4-language titles and statistics."},
        {"path": "maktaba/toc_index.json", "description": "Global searchable index of all Table of Contents headings in 4 languages."},
        {"path": "README.md", "description": "Dataset overview, structure, schema highlights and usage notes."},
        {"path": "DATA_TERMS.md", "description": "Attribution, license and non-commercial use terms."},
    ]
    metadata["resources"] = [r for r in resources if (stage_dir / r["path"]).is_file()]
    save_json_atomic(stage_dir / "dataset-metadata.json", metadata)
    return {
        "slug": DATASET_SLUG,
        "ref": "%s/%s" % (username, DATASET_SLUG),
        "stats": stats,
        "data_files": data_files,
        "data_bytes": data_bytes,
    }


def stage_state(stage_dir):
    entries = {}
    total_bytes = 0
    for path in walk_files(stage_dir):
        rel = path.relative_to(stage_dir).as_posix()
        entries[rel] = sha256_file(path)
        total_bytes += path.stat().st_size
    digest = hashlib.sha256()
    for rel in sorted(entries):
        digest.update(rel.encode("utf-8"))
        digest.update(b"\0")
        digest.update(entries[rel].encode("ascii"))
        digest.update(b"\n")
    return {
        "fingerprint": digest.hexdigest(),
        "staged_files": len(entries),
        "staged_bytes": total_bytes,
    }


def dataset_exists(ref):
    status = subprocess.run(
        ["kaggle", "datasets", "status", ref],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    if status.returncode == 0:
        return True
    slug = ref.split("/", 1)[-1]
    listing = subprocess.run(
        ["kaggle", "datasets", "list", "--mine", "-s", slug],
        stdout=subprocess.PIPE,
        stderr=subprocess.PIPE,
        text=True,
        encoding="utf-8",
        errors="replace",
    )
    return listing.returncode == 0 and ref.lower() in listing.stdout.lower()


def run_kaggle(cmd, success_tokens=(), fail_tokens=(), max_retries=4):
    for attempt in range(1, max_retries + 1):
        say("Running: %s" % " ".join(cmd))
        proc = subprocess.run(
            cmd,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
            encoding="utf-8",
            errors="replace",
        )
        output = (proc.stdout or "").strip()
        if output:
            say(output)
        lowered = output.lower()
        failed = proc.returncode != 0 or any(token in lowered for token in fail_tokens)
        if not failed:
            return True, output
        if any(token in lowered for token in ("429", "too many requests", "rate limit", "slow down", "503", "502", "504")) and attempt < max_retries:
            wait_seconds = 30 * attempt
            say("Kaggle throttled/failed (attempt %d/%d); retrying in %ds..." % (attempt, max_retries, wait_seconds))
            time.sleep(wait_seconds)
            continue
        return False, output
    return False, "Exceeded retry attempts"


def run_kaggle_upload(action, stage_dir, version_note):
    if action == "create":
        cmd = ["kaggle", "datasets", "create", "-p", str(stage_dir), "-u", "-t", "-r", "zip"]
    else:
        cmd = ["kaggle", "datasets", "version", "-p", str(stage_dir), "-m", version_note, "-t", "-r", "zip"]
    fail_tokens = ("dataset version creation error", "dataset creation error", "upload unsuccessful", "traceback")
    ok, output = run_kaggle(cmd, fail_tokens=fail_tokens)
    if ok:
        return ("created" if action == "create" else "versioned"), True, output
    lowered = output.lower()
    if action == "create" and any(token in lowered for token in ("409", "already exists", "duplicate", "conflict")):
        say("Dataset already exists; switching to a new version upload.")
        return run_kaggle_upload("version", stage_dir, version_note)
    return action, False, output


def run_kaggle_metadata_update(ref, stage_dir):
    cmd = ["kaggle", "datasets", "metadata", "--update", "-p", str(stage_dir), ref]
    ok, output = run_kaggle(cmd, fail_tokens=("traceback",))
    return ok, output


def append_summary(markdown):
    summary_path = os.environ.get("GITHUB_STEP_SUMMARY")
    if not summary_path:
        return
    try:
        with open(summary_path, "a", encoding="utf-8") as handle:
            handle.write(markdown.rstrip() + "\n")
    except OSError:
        pass


def stage_only(args):
    out_root = Path(args.stage_only).resolve()
    if out_root.exists():
        shutil.rmtree(out_root)
    out_root.mkdir(parents=True, exist_ok=True)
    info = stage_dataset(out_root, resolve_username())
    state = stage_state(out_root)
    say(
        "Staged %s: %d data files (%s), %d staged files (%s), fingerprint=%s"
        % (
            info["ref"],
            info["data_files"],
            human_size(info["data_bytes"]),
            state["staged_files"],
            human_size(state["staged_bytes"]),
            state["fingerprint"][:12],
        )
    )
    say("Stage directory: %s" % out_root)
    return 0


def main():
    parser = argparse.ArgumentParser(description="Stage and incrementally publish muftiSB dataset to Kaggle.")
    parser.add_argument("--dry-run", action="store_true")
    parser.add_argument("--force", action="store_true")
    parser.add_argument("--stage-only", default="")
    args = parser.parse_args()
    if args.stage_only:
        return stage_only(args)
    username = resolve_username()
    manifest = load_json(MANIFEST_PATH, {"version": 1, "username": username, "dataset": {}})
    if not isinstance(manifest.get("dataset"), dict):
        manifest["dataset"] = {}
    manifest["version"] = 1
    manifest["username"] = username
    tmp_root = Path(tempfile.mkdtemp(prefix="mufti-kaggle-"))
    stage_dir = tmp_root / DATASET_SLUG
    try:
        info = stage_dataset(stage_dir, username)
        state = stage_state(stage_dir)
        ref = info["ref"]
        previous = manifest["dataset"] if manifest["dataset"].get("ref") == ref else {}
        changed = args.force or previous.get("fingerprint") != state["fingerprint"] or not previous.get("created")
        say(
            "Dataset %s: data files=%d (%s), fingerprint=%s, previous=%s, changed=%s"
            % (
                ref,
                info["data_files"],
                human_size(info["data_bytes"]),
                state["fingerprint"][:12],
                str(previous.get("fingerprint", "none"))[:12],
                changed,
            )
        )
        if not changed:
            say("Dataset is up to date; skipping Kaggle upload.")
            append_summary("### Kaggle dataset\n\n- `%s`: unchanged (skipped)" % ref)
            return 0
        exists = dataset_exists(ref)
        action = "version" if exists else "create"
        if args.dry_run:
            say("DRY RUN: would %s %s (staged %d files, %s)" % (action, ref, state["staged_files"], human_size(state["staged_bytes"])))
            append_summary("### Kaggle dataset\n\n- `%s`: dry-run (would %s)" % (ref, action))
            return 0
        now = datetime.now(timezone.utc)
        digest = os.environ.get("GITHUB_SHA", "")[:7] or "local"
        note = "Automated data sync %s (%s)" % (digest, now.strftime("%Y-%m-%d %H:%M UTC"))
        final_action, ok, output = run_kaggle_upload(action, stage_dir, note)
        if not ok:
            say("ERROR: Kaggle upload failed for %s" % ref)
            append_summary("### Kaggle dataset\n\n- `%s`: FAILED" % ref)
            return 1
        meta_ok, meta_output = run_kaggle_metadata_update(ref, stage_dir)
        if not meta_ok:
            say("WARNING: Kaggle metadata/cover update failed: %s" % meta_output)
        manifest["dataset"] = {
            "ref": ref,
            "title": DATASET_TITLE,
            "fingerprint": state["fingerprint"],
            "data_files": info["data_files"],
            "data_bytes": info["data_bytes"],
            "staged_files": state["staged_files"],
            "staged_bytes": state["staged_bytes"],
            "created": True,
            "last_synced_utc": now.strftime("%Y-%m-%dT%H:%M:%SZ"),
            "commit": os.environ.get("GITHUB_SHA", "")[:40] or "local",
            "action": final_action,
        }
        save_json_atomic(MANIFEST_PATH, manifest)
        say("Kaggle sync complete (%s): https://www.kaggle.com/datasets/%s" % (final_action, ref))
        append_summary(
            "### Kaggle dataset\n\n- `%s`: %s\n- Data files: %d (%s)\n- Fingerprint: `%s`"
            % (ref, final_action, info["data_files"], human_size(info["data_bytes"]), state["fingerprint"][:16])
        )
        return 0
    finally:
        shutil.rmtree(tmp_root, ignore_errors=True)


if __name__ == "__main__":
    sys.exit(main())
