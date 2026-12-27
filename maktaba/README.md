# Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib — WebP & Unicode JSON Dataset

Production-ready digital library package containing **19 verified books** (**3,627 pages**, **1,077 visually verified TOC headings**).

> 📱 This dataset is bundled inside the release **Offline APK** and **Portable EXE** (both fully offline), and served live on GitHub Pages for the **Live APK** — download links: [releases/latest](https://github.com/yasinULLAH/muftiSB/releases/latest).

## Folder Structure

```text
maktaba/
├── catalog.json          # Master index of all 19 books (lightweight metadata, paths, counts)
├── toc_index.json        # Flat global search index of all 1,077 verified headings across all books
├── README.md             # Schema & integration guide
└── books/
    └── <slug>/
        ├── book.json     # Full metadata, verified Unicode TOC, headings_by_page, and per-page data
        ├── cover.webp    # Optimized book cover thumbnail (max 600×900)
        └── pages/
            ├── page-0001.webp
            ├── page-0002.webp
            └── ...       # Web-optimized page images (max 1300×1600, quality 76)
```

## JSON Schema Highlights

- **`catalog.json`**: Load on app startup to render the bookshelf grid, language/category filters, and covers without fetching individual `book.json` files.
- **`toc_index.json`**: Load for instant cross-book Urdu & English heading search; each entry links directly to `book_slug`, `pdf_page`, and `image`.
- **`books/<slug>/book.json`**:
  - `title_urdu`, `title_english`, `subtitle_urdu`, `subtitle_english`, `author_urdu`, `author_english`, `publisher`, `language`, `direction` (`rtl` / `ltr`), `category`, `description_urdu`, `description_english`
  - `toc[]`: Visually verified Unicode chapters, headings, and subheadings with `level`, `type`, `title_urdu`, `title_english`, `printed_page`, `pdf_page`, and `image`
  - `headings_by_page`: Quick `pdf_page -> heading[]` lookup for reader headers/breadcrumbs
  - `pages[]`: Per-page `page_number`, `printed_page`, `image`, `width`, `height`, `size_bytes`, `text_source` (`pdf_unicode`, `hocr`, or `none`), `text`, `detected_headings`, and `toc_headings`

## Notes

- All 19 books have visually verified Unicode Urdu/English metadata and full Table of Contents entries mapped to exact PDF page numbers.
- `kitab-ul-nikah` had no Archive.org hOCR layer, so `pages[].text` is empty while its cover, all 126 WebP pages, metadata, and 39 verified Urdu TOC entries are complete.
