# `thisProjectContext.md` — Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (رحمۃ اللہ علیہ)

> **Purpose of this document**: Complete architectural, dataset, schema, UI/UX, and multi-agent pipeline handoff manual. Share this file alongside `index.html` (and any new book PDFs or feature requests) with Gemini or any developer so they have **100% instant, accurate context** to maintain, extend, or add new books to this project without breaking anything.

---

## 1. Project Identity, Live Links & Non-Negotiable Rules

### Core Identity
- **Project Name (Urdu)**: مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ
- **Project Name (English)**: Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)
- **Project Name (Arabic)**: مكتبة فضيلة المفتي السيد مختار الدين شاه رحمه الله تعالى
- **Live Web App (GitHub Pages)**: `https://yasinullah.github.io/muftiSB/`
- **Hosted Dataset Base URL**: `https://yasinullah.github.io/muftiSB/maktaba`
- **GitHub Repository**: `https://github.com/yasinULLAH/muftiSB`
- **Developer**: Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)
- **Current Corpus Totals (Verified Dec 2026)**:
  - **19 Books** across 5 Islamic scholarly categories (`Aqeedah`, `Fiqh`, `Tasawwuf & Islah`, `Dawah & Apologetics`, `Dua & Azkar`, `Islamic Political Thought`)
  - **3,627 Pages** (high-resolution WebP page scans + clean Unicode full text on **3,610** non-blank text pages)
  - **6,156,439 Characters** of verified scholarly Urdu, Arabic, and English Unicode text
  - **1,077 4-Language Table of Contents Entries** (Urdu, English, Arabic, Roman Urdu)

### Non-Negotiable Rules (MUST Preserve in Every Future Edit)
1. **Honorific Rule (Critical)**: Hazrat Mufti Syed Mukhtaruddin Shah Sahib has passed away. **ALWAYS** use **رحمۃ اللہ علیہ** / **Rahmatullahi Alayh** / **رحمه الله تعالى** everywhere in UI chrome, metadata, documentation, and citations. **NEVER** use *دامت برکاتہم* or *Damat Barakatuhum* for the author.
2. **UI Default & Theming**:
   - **Light (white) theme by default** (`theme: 'light'`), with clean dark & auto modes supported.
   - **Urdu-default full RTL interface** (`uiLang: 'ur'`, `displayLang: 'ur'`) with a one-tap **English LTR toggle** (`#btnUiLangToggle`) and 4-language content switcher (`اردو`, `English`, `العربية`, `Roman`).
3. **Typography & Fonts**:
   - **Calibri** is the default Urdu font (`readerTextFont: 'calibri'`), with 7 additional selectable Urdu/Arabic fonts: `jameel` (Jameel Noori Nastaleeq), `nastaliq` (Noto Nastaliq Urdu), `naskh` (Noto Naskh Arabic), `amiri`, `scheherazade` (Scheherazade New), `gulzar`, `lateef`.
   - Zero micro-text (`10px`/`11px` labels were audited and eliminated; optical RTL scaling keeps Urdu body/UI comfortably legible from `13px` to `22px`).
4. **Icons & Audio**:
   - **100% inline SVG icons** (no emoji icons, no external icon font dependencies).
   - **Subtle Web Audio API SFX only** (toggleable + volume slider, default `sfxVolume: 0.25`) — **no background music**.
5. **Engineering Discipline**:
   - **Strictly additive / non-destructive edits**: never delete or regress existing features (Dual-Mode Reader, Night Scan Invert, Zoom, Immersive Mode, PDF/Printed Page Jump, Slide-over TOC Drawer, Study Notes, Bookmarks, History, 3-Language Citations, Export/Import JSON Backup, Local Folder Mount, GitHub Pages One-Click Connect).
   - **Zero-build single-file frontend**: `index.html` must remain a self-contained single HTML file runnable both via GitHub Pages (`https://...`) and directly offline (`file://...`).

---

## 2. Repository & Directory Structure

```text
muftiSB/                                   # GitHub repository root (served by GitHub Pages)
├── index.html                             # Production single-file web app (~769 KB, includes embedded APP_DATA)
├── thisProjectContext.md                  # This master context & handoff file
├── README.md                              # Developer & repository README
├── CLIENT-README.md                       # Non-technical end-user guide
├── FEATURES-REPORT.md                     # Feature & audit summary
├── DATASET-README.md                      # Dataset documentation (synced with maktaba/README.md)
├── whatsapp_message.txt                   # Ready-to-send Urdu & bilingual sharing messages
└── maktaba/                               # Complete static dataset (~370 MB total; ~5.7 MB without WebPs)
    ├── README.md                          # Dataset schema & usage documentation
    ├── catalog.json                       # Master index of all 19 books + corpus stats
    ├── toc_index.json                     # Flattened 1,077-entry 4-language global TOC index
    └── books/
        └── <slug>/                        # One directory per book (19 total)
            ├── book.json                  # Full book metadata, 4-lang TOC, and per-page clean Unicode text
            ├── full_text.txt              # Plain-text UTF-8 dump of the entire book (page-delimited)
            ├── cover.webp                 # Book cover thumbnail
            └── pages/
                ├── page-0001.webp         # 4-digit zero-padded WebP page scans
                ├── page-0002.webp
                └── ...
```

### Build / Intermediate Workspace Files (Used During Compilation)
When rebuilding `index.html` or merging new books, the pipeline maintains:
- `maktaba_app_template.html` (~158 KB): The exact source template of `index.html` containing the injection placeholder `const APP_DATA = /*__APP_DATA__*/null;` on line 726.
- `app_payload.json` (~611 KB): Compact payload compiled from `maktaba/catalog.json`, `maktaba/toc_index.json`, base64 cover thumbnails, and 5 clean Unicode sample pages per book.
- `clean_ocr/*.jsonl`: Vision-transcribed page records (`{"slug": "...", "page": N, "text": "..."}`) produced by parallel subagent workers.
- `merge_clean_unicode.py`: Deterministic Python compiler that merges `clean_ocr/*.jsonl` into all `book.json`, `full_text.txt`, `catalog.json`, `app_payload.json`, and compiles `index.html`.

---

## 3. Complete 19-Book Catalog Inventory

| # | Slug | Urdu Title | English Title | Category | Lang | Pages | Text Pages | Clean Chars | TOC Entries | Text Source |
|---:|---|---|---|---|---|---:|---:|---:|---:|---|
| 1 | `aaina-i-iman` | آئینہ ایمان | Aaina-i-Iman (The Mirror of Faith) | Aqeedah | `ur` | 150 | 150 | 234,824 | 91 | `vision_unicode` |
| 2 | `aqida-aur-aqidat` | عقیدہ اور عقیدت | Aqida Aur Aqidat | Aqeedah | `ur` | 248 | 248 | 401,082 | 67 | `vision_unicode` |
| 3 | `atheism-to-islam` | دہریت سے اسلام تک (انگریزی ترجمہ) | Atheism to Islam | Dawah & Apologetics | `en` | 126 | 124 | 397,788 | 129 | `pdf_unicode+vision_unicode` |
| 4 | `dahriyyat-se-islam-ki-taraf` | دہریت سے اسلام کی طرف | Dahriyyat Se Islam Ki Taraf | Dawah & Apologetics | `ur` | 203 | 203 | 380,794 | 76 | `vision_unicode` |
| 5 | `hajj-o-umrah-asan-tariqa` | حج و عمرہ اور اُن کا آسان و مختصر طریقہ | Hajj and Umrah: An Easy and Concise Guide | Fiqh | `ur` | 77 | 76 | 75,486 | 38 | `vision_unicode` |
| 6 | `imani-sifaat-vol-1` | ایمانی صفات (جلد اول) | Imani Sifaat (Volume 1) | Tasawwuf & Islah | `ur` | 551 | 551 | 993,706 | 33 | `vision_unicode` |
| 7 | `imani-sifaat-vol-2` | ایمانی صفات (جلد دوم) | Imani Sifaat (Volume 2) | Tasawwuf & Islah | `ur` | 521 | 521 | 967,116 | 39 | `vision_unicode` |
| 8 | `islahi-majalis` | اصلاحی مجالس | Islahi Majalis (Gatherings of Spiritual Reformation) | Tasawwuf & Islah | `ur` | 194 | 193 | 270,970 | 183 | `vision_unicode` |
| 9 | `islam-aur-aaj-ka-musalman` | اسلام اور آج کا مسلمان | Islam and Today's Muslim | Tasawwuf & Islah | `ur` | 17 | 17 | 28,084 | 12 | `vision_unicode` |
| 10 | `islam-kay-naam-par-rooh-i-islam-ko-mitanai-ki-shaitani-sazish` | اسلام کے نام پر روحِ اسلام کو مٹانے کی شیطانی سازشیں | Satanic Conspiracies to Erase the Spirit of Islam in the Name of Islam | Aqeedah | `ur` | 32 | 32 | 58,529 | 38 | `vision_unicode` |
| 11 | `kitab-ul-haidh` | کتاب الحیض | Kitab-ul-Haidh | Fiqh | `ur` | 167 | 167 | 207,519 | 48 | `vision_unicode` |
| 12 | `kitab-ul-nikah` | کتاب النکاح | Kitab-ul-Nikah (The Book of Marriage) | Fiqh | `ur` | 126 | 126 | 207,512 | 39 | `vision_unicode` |
| 13 | `kitab-ul-qasam` | کتاب القسم | Kitab-ul-Qasam | Fiqh | `ur` | 101 | 89 | 150,943 | 80 | `vision_unicode` |
| 14 | `kitab-ul-talaq` | کتاب الطلاق | Kitab-ul-Talaq (The Book of Divorce) | Fiqh | `ur` | 242 | 242 | 455,910 | 101 | `vision_unicode` |
| 15 | `munajatul-faqeer-english` | مُنَاجَاةُ الْفَقِيرِ إِلَى مَوْلَاهُ الْغَنِيِّ الْخَبِيرِ (انگریزی) | Munajat-ul-Faqeer (English) | Dua & Azkar | `en-ar` | 154 | 154 | 174,519 | 12 | `vision_unicode` |
| 16 | `munajatul-faqeer-urdu` | مُنَاجَاةُ الْفَقِيرِ إِلَى مَوْلَاهُ الْغَنِيِّ الْخَبِيرِ (اردو) | Munajat-ul-Faqeer (Urdu) | Dua & Azkar | `ur-ar` | 207 | 206 | 145,586 | 12 | `vision_unicode` |
| 17 | `raah-i-mohabbat` | راہِ محبت | Raah-i-Mohabbat (The Path of Love) | Tasawwuf & Islah | `ur` | 74 | 74 | 135,240 | 44 | `vision_unicode` |
| 18 | `radd-e-jamhooriyat` | رد جمہوریت | Radd-e-Jamhooriyat (Refutation of Democracy) | Islamic Political Thought | `ur` | 25 | 25 | 43,610 | 12 | `vision_unicode` |
| 19 | `zikrullah-kay-fazail-wa-masail` | ذکر اللہ کے فضائل و مسائل | Zikrullah Kay Fazail Wa Masail | Dua & Azkar | `ur` | 412 | 412 | 827,221 | 23 | `vision_unicode` |
| **TOTAL** | **19 Books** | — | — | **6 Categories** | — | **3,627** | **3,610** | **6,156,439** | **1,077** | **100% Clean Unicode** |

---

## 4. Data Schemas & File Contracts

### 4.1 `maktaba/catalog.json`
Master registry of all books.
```json
{
  "schema_version": "2.0",
  "generated_at": "2026-12-27T11:39:50Z",
  "collection_title_urdu": "مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
  "collection_title_english": "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib",
  "collection_title_arabic": "مكتبة فضيلة المفتي السيد مختار الدين شاه",
  "collection_title_roman_urdu": "Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib Rahmatullahi Alayh",
  "source_collection_url": "...",
  "total_books": 19,
  "total_pages": 3627,
  "total_text_pages": 3610,
  "total_text_chars": 6156439,
  "total_toc_entries": 1077,
  "toc_languages": ["ur", "en", "ar", "ru"],
  "total_webp_mb": 365.0,
  "books": [
    {
      "slug": "aaina-i-iman",
      "title_urdu": "آئینہ ایمان",
      "title_english": "Aaina-i-Iman (The Mirror of Faith)",
      "title_arabic": "مرآة الإيمان",
      "title_roman_urdu": "Aaina-e-Iman",
      "subtitle_urdu": "...",
      "subtitle_english": "...",
      "author_urdu": "حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ",
      "author_english": "Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)",
      "publisher": "...",
      "language": "ur",
      "direction": "rtl",
      "category": "Aqeedah",
      "description_urdu": "...",
      "description_english": "...",
      "page_count": 150,
      "page_offset": 6,
      "toc_count": 91,
      "text_source": "vision_unicode",
      "text_pages_count": 150,
      "text_char_count": 234824,
      "total_webp_mb": 14.2,
      "cover_image": "books/aaina-i-iman/cover.webp",
      "book_json": "books/aaina-i-iman/book.json",
      "full_text_file": "books/aaina-i-iman/full_text.txt",
      "pages_dir": "books/aaina-i-iman/pages",
      "source_url": "...",
      "pdf_download_url": "..."
    }
  ]
}
```

### 4.2 `maktaba/toc_index.json`
Flattened global 4-language Table of Contents index (`1,077` entries) used for cross-book topic lookup and external consumers.
```json
{
  "schema_version": "2.0",
  "generated_at": "2026-12-27T10:20:01Z",
  "languages": ["ur", "en", "ar", "ru"],
  "total_entries": 1077,
  "entries": [
    {
      "book_slug": "aaina-i-iman",
      "book_title_urdu": "آئینہ ایمان",
      "book_title_english": "Aaina-i-Iman (The Mirror of Faith)",
      "book_title_arabic": "مرآة الإيمان",
      "book_title_roman_urdu": "Aaina-e-Iman",
      "language": "ur",
      "category": "Aqeedah",
      "toc_id": "aaina-i-iman-toc-001",
      "level": 1,
      "type": "preface",
      "title_urdu": "تقریظ شیخ الحدیث حضرت مولانا محمد حسن جان صاحب مدنی رحمۃ اللہ علیہ",
      "title_english": "Endorsement by Shaykh al-Hadith Hazrat Maulana Muhammad Hasan Jan Sahib Madani (may Allah have mercy on him)",
      "title_arabic": "تقريظ شيخ الحديث حضرت مولانا محمد حسن جان صاحب المدني رحمه الله عليه",
      "title_roman_urdu": "Taqreez Shaykh-ul-Hadith Hazrat Maulana Muhammad Hasan Jan Sahib Madani Rahmatullahi Alayh",
      "printed_page": 1,
      "pdf_page": 7,
      "image": "books/aaina-i-iman/pages/page-0007.webp"
    }
  ]
}
```

### 4.3 `maktaba/books/<slug>/book.json`
Per-book database loaded on demand by the reader and full-text search engine.
```json
{
  "schema_version": "2.0",
  "generated_at": "2026-12-27T11:39:50Z",
  "slug": "aaina-i-iman",
  "title_urdu": "آئینہ ایمان",
  "title_english": "Aaina-i-Iman (The Mirror of Faith)",
  "title_arabic": "مرآة الإيمان",
  "title_roman_urdu": "Aaina-e-Iman",
  "author_urdu": "...",
  "author_english": "...",
  "language": "ur",
  "direction": "rtl",
  "category": "Aqeedah",
  "page_count": 150,
  "page_offset": 6,
  "text_source": "vision_unicode",
  "text_pages_count": 150,
  "text_char_count": 234824,
  "cover_image": "cover.webp",
  "full_text_file": "full_text.txt",
  "toc_count": 91,
  "toc": [
    {
      "id": "aaina-i-iman-toc-001",
      "order": 1,
      "level": 1,
      "type": "preface",
      "title_urdu": "...",
      "title_english": "...",
      "title_arabic": "...",
      "title_roman_urdu": "...",
      "printed_page": 1,
      "pdf_page": 7,
      "image": "pages/page-0007.webp"
    }
  ],
  "headings_by_page": {},
  "pages": [
    {
      "page_number": 1,
      "printed_page": null,
      "image": "pages/page-0001.webp",
      "width": 1224,
      "height": 1584,
      "size_bytes": 18142,
      "text_source": "vision_unicode",
      "text": "Clean verbatim Unicode page text...",
      "detected_headings": [],
      "toc_headings": []
    }
  ]
}
```
> **Note**: `detected_headings` is intentionally cleared (`[]`) across all books to ensure zero legacy garbled hOCR strings survive anywhere in `book.json`. Clean structured headings live in `toc` and `toc_headings`.

### 4.4 `maktaba/books/<slug>/full_text.txt`
UTF-8 plain-text export of the entire book for grep, offline reading, NLP, or RAG indexing:
```text
================================================================================
BOOK: آئینہ ایمان | Aaina-i-Iman (The Mirror of Faith)
AUTHOR: ...
SLUG: aaina-i-iman | PAGES: 150
TEXT SOURCE: vision_unicode
================================================================================

--- Page 1 ---
...

--- Page 7 (Printed: 1) ---
...
```

### 4.5 Embedded `APP_DATA` Payload inside `index.html` (`app_payload.json`)
Injected at line 726 (`const APP_DATA = {...};`) so `index.html` renders the complete 19-book catalog, cover thumbnails, all 1,077 4-language TOC entries, and 5 clean Unicode sample pages per book **instantly with zero network requests**.
- `meta`: `{ title_urdu, title_english, title_arabic, total_books, total_pages, total_text_pages, total_text_chars, total_toc_entries, generated_at }`
- `books`: Array of 19 book metadata objects (same core fields as `catalog.json`).
- `covers`: `{ [slug]: "data:image/webp;base64,..." }` compact embedded cover thumbnails.
- `toc`: Compact 10-tuple array for minimal bundle size:
  `[slug, id, level, type, printed_page, pdf_page, title_urdu, title_english, title_arabic, title_roman_urdu]`
- `samples`: `{ [slug]: [ { page, printed_page, text } ] }` (5 substantive clean Unicode sample pages per book, truncated to 1,400 chars each, used as offline preview fallback if neither remote `maktaba/` nor a local folder is connected).

---

## 5. Frontend Architecture (`index.html`)

### Tech Stack
- **Single-file HTML5 + CSS3 + Vanilla JavaScript (ES6 IIFE)** — zero bundler, zero npm runtime, zero backend server required.
- **Styling**: Tailwind CSS CDN (`https://cdn.tailwindcss.com/3.4.17`) + custom CSS variables (`--bg-*`, `--surface-*`, `--text-*`, `--border-*`, `--accent-*`) supporting Light, Dark, and System themes + Paper tones (`white`, `sepia`, `dark`).
- **Fonts**: Google Fonts (`Inter`, `Noto Nastaliq Urdu`, `Noto Naskh Arabic`, `Amiri`, `Scheherazade New`, `Gulzar`, `Lateef`) plus system fallbacks (`Calibri`, `Jameel Noori Nastaleeq`).

### 4-Tier Dataset Resolution Engine
The app seamlessly loads `books/<slug>/book.json` and `books/<slug>/pages/page-XXXX.webp` in this priority order:
1. **Mounted Local Folder (`localFiles.connected === true`)**: User selects their local `maktaba/` folder via `<input type="file" webkitdirectory>` in Settings (`handleFolderFiles`). Reads `book.json` via `File.text()` and creates object URLs for `.webp` scans — **100% offline**, zero server needed!
2. **Custom / GitHub Pages Base URL (`state.baseUrl`)**: Configured in Settings (with a one-click **Use GitHub Pages** button setting `https://yasinullah.github.io/muftiSB/maktaba`).
3. **Relative `./maktaba/` over HTTP/HTTPS (`canUseRelativeHttp`)**: When hosted on GitHub Pages (`https://yasinullah.github.io/muftiSB/`) or `python3 -m http.server`, automatically fetches `./maktaba/books/<slug>/book.json` and `./maktaba/books/<slug>/pages/page-XXXX.webp`.
4. **Embedded Offline Fallback (`APP_DATA.samples[slug]`)**: If opened standalone via `file://` without connecting a folder or base URL, gracefully renders the embedded clean Unicode sample pages and guides the user to connect either GitHub Pages or their local `maktaba/` folder.

### Client-Side State & `localStorage` Persistence (`maktaba_*` prefix)
All user preferences and study data persist locally via `storage.get(key, fallback)` / `storage.set(key, val)` (stored under `window.localStorage` key `'maktaba_' + key`):

| `localStorage` Key | Default | Description |
|---|---|---|
| `maktaba_uiLang` | `'ur'` | Interface chrome language (`'ur'` RTL or `'en'` LTR) |
| `maktaba_displayLang` | `'ur'` | Content display language (`'ur'`, `'en'`, `'ar'`, `'ru'`) |
| `maktaba_theme` | `'light'` | App color theme (`'light'`, `'dark'`, `'auto'`) |
| `maktaba_sidebarCollapsed` | `false` | Desktop sidebar collapsed state |
| `maktaba_sfxEnabled` | `true` | Web Audio subtle click/page-turn SFX toggle |
| `maktaba_sfxVolume` | `0.25` | SFX volume (`0.0` to `1.0`) |
| `maktaba_baseUrl` | `''` | Optional remote dataset base URL (e.g. GitHub Pages) |
| `maktaba_libSort` | `'default'` | Library sort order |
| `maktaba_libLayout` | `'grid'` | Library view layout (`'grid'` or `'list'`) |
| `maktaba_recentSearches` | `[]` | Recent search queries |
| `maktaba_readerPaper` | `'white'` | Unicode text reader paper tone (`'white'`, `'sepia'`, `'dark'`) |
| `maktaba_readerZoom` | `100` | Reader zoom percentage |
| `maktaba_readerNightInvert` | `false` | CSS invert filter for comfortable night reading of scanned WebPs |
| `maktaba_readerTextFont` | `'calibri'` | Selected Urdu/Arabic reader font key (8 options) |
| `maktaba_bookmarkedBooks` | `[]` | Array of bookmarked book slugs |
| `maktaba_bookmarkedPages` | `[]` | Array of `{ slug, page, ts }` bookmarked pages |
| `maktaba_notes` | `{}` | Map of `"<slug>::<page>" -> { slug, page, text, ts }` study notes |
| `maktaba_history` | `{}` | Map of `<slug> -> { page, ts }` last-read page per book |

### Key Frontend Functions Map
- **Text & Search**: `normText(s)` (strips Arabic harakaat `\u064B-\u065F`, normalizes Alef/Ya/Ha/Kaf/Waw variants for forgiving cross-script search), `highlightMatch(rawText, rawQuery)` (highlights on raw string *before* `escHtml` to prevent broken HTML entities), `renderSearch()` (instant 4-language TOC search + optional full-text search across loaded `book.json` pages).
- **Views & Navigation**: `setView()`, `renderActiveView()`, `renderLibrary()`, `renderBookDetail()`, `renderDetailToc()`, `renderSaved()`, `renderSettings()`.
- **Dual-Mode Reader**: `openReader()`, `closeReader()`, `renderReader()`, `goNextPage()`, `goPrevPage()`, `toggleImmersive()`, `openJumpModal()` (supports both PDF page and Printed page jump via `page_offset`), `openTocDrawer()`, `ensureLocalBookLoaded()`, `getPageImageUrl()`.
- **Study Tools**: `toggleBookBookmark()`, `togglePageBookmark()`, `openNoteModal()`, `openCitationModal()` (3-language scholarly citations: Urdu, English, Arabic), JSON Backup Export/Import via `downloadBlob()`.
- **UI Localization**: `applyUiLang()`, `applyTheme()`, `applyUrduFont()`, `applySidebar()`, `getBookTitle()`, `getTocTitle()`.

---

## 6. How We Built Everything — Complete Pipeline & Multi-Agent Workflow

This project was built through an iterative, quality-audited pipeline that solved one of the hardest problems in Urdu digital libraries: **converting Nastaliq Urdu book scans into 100% clean, searchable Unicode**.

### Phase 1: Acquisition & Page Rendering
1. Collected all 19 books of Hazrat Mufti Syed Mukhtaruddin Shah Sahib (رحمۃ اللہ علیہ) from Archive.org / source PDFs.
2. Rendered all **3,627 pages** to crisp, lightweight **WebP** images (`pages/page-0001.webp` .. `page-XXXX.webp`) + `cover.webp` thumbnails (~277 MB total, ideal for fast static hosting on GitHub Pages).
3. Computed exact `page_offset` values for every book so users can jump by either **PDF page** or **Printed page**.

### Phase 2: 4-Language Scholarly TOC Extraction & Translation
1. Extracted structured Tables of Contents from all 19 books (**1,077 entries**) with `level`, `type`, `printed_page`, and `pdf_page`.
2. Used parallel subagents to produce accurate, scholarly **4-language TOC titles** (`title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`) and compiled `maktaba/toc_index.json`.

### Phase 3: Solving the Nastaliq Urdu OCR Problem (Why Traditional OCR Failed)
- **Root Cause**: Archive.org hOCR and standard Tesseract OCR severely garble Urdu Nastaliq typography (broken ligatures, merged words, garbage Latin/digit symbols, reversed Arabic verses in PDF text layers).
- **Only 1 of 19 books** (`atheism-to-islam`, English) had embedded PDF Unicode — and even its 39 pages containing Arabic Quranic verses and Urdu couplets suffered from **visually reversed Arabic characters** (e.g. `ْلَه ىٰتَا` instead of `هَلْ أَتَىٰ`).

### Phase 4: The 4-Wave Parallel Multi-Agent Multimodal Vision Transcription Pipeline
To achieve publication-grade, 100% verbatim Unicode across **all 3,627 pages**, we engineered a parallel multi-agent vision transcription workflow:
1. **Concurrency Architecture**:
   - Platform cap: maximum **10 parallel subagent conversations** at a time.
   - Instead of spawning >10 conversations, we spawned **10 reusable specialist workers** once and dispatched **4 sequential waves** (plus 1 targeted 2-worker cleanup pass) via `send_message(conversation_id=...)` — 41 clean JSONL batches total!
2. **Optimal Workload Sizing (Key Lesson Learned)**:
   - Early test showed assigning >120 pages to a single worker risked hitting turn/context limits before finishing (`kitab-ul-nikah` initially stopped at 96/126).
   - **Sweet spot**: **75 to 104 pages per worker per wave**, viewing **8 WebP page scans per turn** (`view_file` in parallel) = ~10–13 turns per worker, achieving **100% completion rate across Waves 2, 3, and 4**.
3. **Incremental Crash-Safe Output Format**:
   - Each worker wrote completed pages **immediately after every 8-page batch** to its own dedicated JSONL file (`clean_ocr/w01_*.jsonl` .. `w41_*.jsonl`) using Python `json.dumps(..., ensure_ascii=False)`:
     ```json
     {"slug": "imani-sifaat-vol-1", "page": 350, "text": "..."}
     ```
   - Zero file lock contention (1 unique file per worker) and zero lost progress if a worker stopped early.
4. **Targeted Cleanup Pass (`atheism-to-islam`)**:
   - Programmatically scanned `atheism-to-islam` for any page matching Arabic Unicode regex `[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]` → identified exactly **39 pages**.
   - Dispatched 2 fast workers (20 + 19 pages, ~30 seconds) to re-transcribe those 39 pages via vision, fixing every reversed Quranic ayah and Urdu couplet.
5. **Deterministic Audit, Merge & Packaging (`merge_clean_unicode.py`)**:
   - Audited all 41 JSONL files: **0 bad JSON lines**, **0 missing pages** (`3,501/3,501` scanned pages + `39/39` `atheism-to-islam` Arabic pages), **0 `\ufffd` replacement characters**, **0 stray markdown fences**.
   - Normalized line endings, stripped control characters (preserving Urdu/Arabic ZWNJ `\u200c`), cleared legacy hOCR `detected_headings: []`, rebuilt all 19 `book.json` and `full_text.txt` files, updated `catalog.json` and `app_payload.json`, recompiled `index.html`, and verified JS syntax with `node --check` (`exit 0`).
   - Packaged TWO deliverables:
     - **Lightweight Drop-in Update ZIP (~5.7 MB)**: `index.html` + all updated JSON/TXT files (no unchanged WebPs) for instant GitHub push.
     - **Complete All-in-One Archive ZIP (~372 MB)**: Full offline bundle with all 3,627 WebP scans.

---

## 7. Playbook: How to Add New Books in the Future

Whenever new PDF books of Hazrat Mufti Syed Mukhtaruddin Shah Sahib (رحمۃ اللہ علیہ) arrive, hand the new PDF(s) + this `thisProjectContext.md` (and current `maktaba_app_template.html` + `maktaba/catalog.json` + `maktaba/toc_index.json`) to Gemini and follow this exact 7-step SOP:

### Step 1: Choose a Clean Slug & Directory
- Create lowercase kebab-case slug (e.g., `maktaba/books/<new-slug>/`).
- Render PDF pages via `pdftoppm` / `pypdfium2` + Pillow to WebP (`quality=80`, max width ~1200–1400px) as `pages/page-0001.webp`, `page-0002.webp`, ... (4-digit zero-padded).
- Generate `cover.webp` (from page 1) and a compact base64 WebP thumbnail (~2–4 KB) for `app_payload.json["covers"][slug]`.

### Step 2: Extract & Translate 4-Language Metadata + TOC
- Inspect the book's title page and Fihrist (Table of Contents) pages via `view_file`.
- Determine `page_offset` (`pdf_page - printed_page`).
- Produce exact 4-language book titles (`title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`), `category`, `language` (`ur`, `en`, `ur-ar`, `en-ar`), `direction` (`rtl` or `ltr`), and `author_urdu` / `author_english` (**always using رحمۃ اللہ علیہ / Rahmatullahi Alayh**).
- Produce every TOC entry with all 4 languages (`title_urdu`, `title_english`, `title_arabic`, `title_roman_urdu`), `level`, `type`, `printed_page`, and `pdf_page`.

### Step 3: Run Multi-Agent Vision Transcription (for Scanned / Urdu / Arabic Books)
- Partition pages into chunks of **75–90 pages per worker** (up to **10 parallel subagents** per wave).
- Give each subagent this exact rule set:
  1. View 8 WebP page images per turn via `view_file`.
  2. Transcribe **100% verbatim** Urdu Nastaliq, Arabic Quranic verses/Hadith (with accurate diacritics), and English text. Preserve paragraphs, footnotes, and headings. Never summarize or skip lines.
  3. Immediately append each page as a single UTF-8 JSON line (`ensure_ascii=False`) to `clean_ocr/<worker_file>.jsonl`:
     `{"slug": "<new-slug>", "page": N, "text": "..."}`
  4. Verify page count and JSON validity before finishing.
- *(If the new book is a digital English PDF with embedded Unicode, extract via `pypdf`/`pymupdf` first, then run a quick vision pass ONLY on pages matching `[\u0600-\u06FF\uFB50-\uFDFF\uFE70-\uFEFF]` to fix reversed Arabic.)*

### Step 4: Audit Coverage & Quality
- Verify `len(pages) == expected_page_count`, `0` missing pages, `0` invalid JSON lines, `0` `\ufffd` characters, and spot-check 3–5 random pages against their WebP scans.

### Step 5: Generate Book Files & Update Master Indexes
1. Write `maktaba/books/<new-slug>/book.json` matching Schema §4.3 (`text_source: "vision_unicode"`, `detected_headings: []`).
2. Write `maktaba/books/<new-slug>/full_text.txt` matching Schema §4.4.
3. Append the new book entry to `maktaba/catalog.json` and recompute `total_books`, `total_pages`, `total_text_pages`, `total_text_chars`, `total_toc_entries`, `total_webp_mb`.
4. Append the new book's 4-language TOC entries to `maktaba/toc_index.json` and update `total_entries`.

### Step 6: Recompile `index.html` & Verify
1. Rebuild `app_payload.json` (`meta`, `books`, `covers`, `toc` 10-tuples, and `samples` with 5 clean Unicode pages for the new book).
2. Inject `app_payload.json` into `maktaba_app_template.html` replacing `const APP_DATA = /*__APP_DATA__*/null;` (escaping `</` as `<\/`).
3. Output `index.html` and verify:
   - Extract main `<script>` and run `node --check` (`exit 0`).
   - Visually test in headless browser / Canvas (`0 console errors`, verify new book appears in Library, TOC search, and Dual-Mode Reader).

### Step 7: Deploy to GitHub Pages
- Copy the new `maktaba/books/<new-slug>/` folder, updated `maktaba/catalog.json`, `maktaba/toc_index.json`, and updated `index.html` into the `muftiSB` repository and `git push`. GitHub Pages automatically serves the updated app and dataset at `https://yasinullah.github.io/muftiSB/`.

---

## 8. Quick-Start Prompt Template for Future Gemini Sessions

When starting a new Gemini chat with this file attached, you can simply paste:

> *"Read `thisProjectContext.md` carefully—it has the complete architecture, schemas, rules, and pipeline for my Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (رحمۃ اللہ علیہ) app. Keep all non-negotiable rules intact (رحمۃ اللہ علیہ honorific, white default theme, Calibri default Urdu font, Urdu-default RTL UI, inline SVGs, strictly additive edits). Here is what I want to do next: [describe new feature OR attach new PDF book(s) to add using Section 7's pipeline]."*

---

## 9. Twin-App Reference & v1.0.17 Architecture Upgrade (2026-12-30)

- **Twin App:** `C:\phpserver\www\PeerZulfiqarSB` (*Maktaba Khutbaat-e-Faqeer*) shares the **exact same frontend engine, UI shell, reader, search engine, M3 progress system, and PWA runtime-cache architecture** as `muftiSB`, with completely separate author/honorific, dataset, `localStorage` (`maktaba_`), `IndexedDB` (`maktaba_offline_v1`), App ID (`com.yasinullah.maktaba`), URLs, icons, and `QUICK_TOPICS`. See [`GEMINI.md`](GEMINI.md) for the full sync vs project-specific matrix.
- **Upgrades Synced from `PeerZulfiqarSB` v1.0.20 into `muftiSB`:**
  - **Split `app_data.js` (`644.7 KB`, `660,199` B)** + lean **`index.html` (`388.69 KB`, `6,599` lines)** with streaming progress boot splash (`#bootSplash`) and `<script>` fallback.
  - **Pre-paint `<head>` script** preventing English→Urdu reload flash and applying saved theme before first paint.
  - **Auto-loaded full-text bundle `maktaba/matan_index.json.gz`** (**`2.48 MB`** / `2,599,380` B gzip-9, `10.13 MB` raw, covering all 19 books / 3,610 text pages; built by `tools/build_matan_bundle.py`).
  - **Urdu Synonym Dictionary `maktaba/search_synonyms.json`** (**280 generic Islamic/Fiqh/Tasawwuf synonym groups / 732 terms**, zero author-specific terms).
  - **Google-standard matan search**: exact phrase boost, repetition count, proximity bonus (`<140 chars`), diacritic-tolerant regex highlighting, smart snippets, idle norm warming, and auto-scroll highlight in Matan tab.
  - **Material 3 global progress system (`gprog`)**: top linear bar, floating pill chip (`%`, MB, MB/s, ETA, cancel button), and inline progress cards.
  - **Rich-Text Matan Formatter (`formatMatanPage()`)**: structured Islamic book typography + Rich Text On/Off toggle + 3-step line spacing (`compact` / `normal` / `spacious`).
  - **Quick Reader Toolbar**: First/Last page, Zoom Out/Reset/In, Fit Width, Fit Screen, Rotate 90°, Night Invert, Fullscreen/Immersive.
  - **PWA v2 Runtime Cache (`sw.js` `APP_VERSION = '1.0.17'`)**: lean shell precache (`pwa-cache-1.0.17`) + persistent runtime cache (`pwa-runtime-v1`, 600-entry LRU trim, fonts exempt), `/downloads/*.zip` bypass.
  - **Bilingual `offline.html`** (Urdu RTL + English LTR, dark mode support).
  - **Backup / Restore v3.0** (includes `readerMatanRich`, `readerMatanSpacing`, `autoDownloadDone`, and offline books list) & modal visibility safety.
  - **CI Release Packaging (`.github/workflows/release.yml`)**: bundles `app_data.js` into both offline Android APK and embedded Windows Tauri EXE payloads.
- **Updated Build Scripts:**
  - `tools/build_matan_bundle.py`: generates `maktaba/matan_index.json.gz`.
  - `tools/build_app_data.py`: generates `app_data.js` (including `synonyms` & optional `extra_toc`) and auto-updates `TOTAL` and `gzTotal` byte counts in `index.html`.
