# Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh) — v2.0 (4-Language TOC + Full Unicode Text + WebP + Production Web App)

> 📱 **This dataset is also shipped as ready-to-use apps:** Android APK (offline + live) and a portable Windows EXE are built automatically on every commit — see the [latest release](https://github.com/yasinULLAH/muftiSB/releases/latest) or the [Download & Install section of the main README](https://github.com/yasinULLAH/muftiSB#-download--install-apk-and-exe).

Production-ready digital library dataset and audited single-file HTML5 web application containing **19 verified books**, **3,627 optimized WebP pages**, **3,610 Unicode OCR/text pages (6,156,439 characters)** across all 19 books, and **1,077 visually verified Table of Contents headings** translated into **all 4 languages (Urdu, English, Arabic, Roman Urdu)**.

## Live Hosting & Repository
- **Live Web App (GitHub Pages):** [https://yasinullah.github.io/muftiSB/](https://yasinullah.github.io/muftiSB/)
- **GitHub Repository:** [https://github.com/yasinULLAH/muftiSB](https://github.com/yasinULLAH/muftiSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/muftiSB/maktaba`

## Folder Structure

```text
maktaba-release/
├── index.html            # Audited, mobile-first single-file HTML5 digital library app
└── maktaba/
    ├── catalog.json      # Master index of all 19 books (4-language titles, offsets, stats, paths)
    ├── toc_index.json    # Global search index of all 1,077 headings in Urdu, English, Arabic & Roman Urdu
    ├── README.md         # Schema & integration guide
    └── books/
        └── <slug>/
            ├── book.json     # Full metadata, 4-language TOC, headings_by_page, and per-page Unicode text
            ├── full_text.txt # Clean page-marked plain Unicode text export of the entire book
            ├── cover.webp    # Optimized cover thumbnail
            └── pages/
                └── page-0001.webp ...
```

## 4-Language TOC Fields
Every TOC entry in `toc_index.json` and `books/<slug>/book.json` includes:
- `title_urdu` — Verified Urdu Unicode
- `title_english` — Scholarly English
- `title_arabic` — Classical/Modern Standard Arabic (الفصحى)
- `title_roman_urdu` — Pure ASCII Roman Urdu (zero diacritics) for fast phonetic search

## Production Web App (`index.html`) Integration
The companion single-file HTML5 web application (`index.html`) integrates directly with this dataset via a **3-Tier Asset Resolver**:
1. **Local Folder Mount (100% Offline)**: Click **Mount Folder** in the app and select the `maktaba/` directory to unlock all 3,627 WebP scans, all 19 `book.json` files, and full-body 6.16M-character Unicode search directly from disk (`file://` or any browser).
2. **Automatic Relative HTTP/HTTPS Resolution**: Serve `index.html` alongside the `maktaba/` folder on any static web server (`python3 -m http.server`, GitHub Pages, Netlify, Cloudflare Pages, cPanel) for zero-click loading of `./maktaba/books/<slug>/...`.
3. **Custom Remote Base URL**: Configure an external CDN or static host URL in **Data & Settings** to stream `book.json` and `pages/page-XXXX.webp` from remote storage.

## Included App Modules (Audited Production Build)
- **Library Home & Discovery**: 19 books catalog, Continue Reading resume card, 6 category filters, language filter, 5 sort modes, Grid/List toggle, and quick book bookmarking.
- **4-Language Global & Full-Text Search**: Cross-script normalization (diacritics + Alef/Yeh/Heh/Kaf unification), 120ms debounced relevance ranking, raw-text-safe match highlighting, Quick Topic chips, Recent Searches, and optional 6.16M-character Full-Text Body Search.
- **Dual-Mode Book Reader**: High-speed WebP Scan Mode (60%–220% zoom, Night Scan Invert) + Unicode Text Mode (White/Sepia/Dark paper, Naskh/Nastaliq font toggle, Copy Page Text, Download `.txt`), RTL-aware pagination & swipes, direct PDF & Printed Book Page jump modal, slide-over 4-language TOC drawer, and Immersive fullscreen mode.
- **Study Notes, Bookmarks, History & Scholarly Citations**: Per-page study notes, bookmarked books & saved pages, chronological history, and 3-language scholarly citations (English, Urdu, Arabic).
- **Backup/Restore & Settings**: Full JSON Backup Export/Import, Light/Dark/Auto themes, Web Audio SFX toggle + volume control, and interactive Keyboard Shortcuts guide.

## Accompanying Documentation Files
- `README.md` — Complete bilingual (English & Urdu) GitHub technical & user documentation.
- `CLIENT-README.md` — Pure simple Urdu non-technical end-user handbook & exhaustive FAQ for clients.
- `FEATURES-REPORT.md` — Structured executive & technical feature, capability, and reliability report.
- `DATASET-README.md` — Dataset schema and app integration reference (this file).
