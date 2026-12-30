# 📚 Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh) — Digital Library Web App
# مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ — ڈیجیٹل لائبریری ویب ایپ

<div align="center">

[![Latest Release](https://img.shields.io/github/v/release/yasinULLAH/muftiSB?display_name=tag&logo=github&label=release)](https://github.com/yasinULLAH/muftiSB/releases/latest)
[![Build & Release](https://github.com/yasinULLAH/muftiSB/actions/workflows/release.yml/badge.svg?branch=main)](https://github.com/yasinULLAH/muftiSB/actions/workflows/release.yml)
[![Platforms](https://img.shields.io/badge/platform-Android%20APK%20%7C%20Windows%20EXE-0f766e)](https://github.com/yasinULLAH/muftiSB/releases/latest)

**Production-Ready, Mobile-First, 4-Language Islamic Digital Library & Research Platform**  
**موبائل فرسٹ، چار زبانوں میں مکمل اسلامی ڈیجیٹل لائبریری اور تحقیقی پلیٹ فارم**

`19 Verified Books` · `3,627 WebP Pages` · `3,610 Unicode Text Pages (6.16M+ Chars)` · `1,077 4-Language TOC Headings` · `100% Client-Side & Offline-Capable`

🌐 **Live Web App (GitHub Pages):** [https://yasinullah.github.io/muftiSB/](https://yasinullah.github.io/muftiSB/)  
💻 **GitHub Repository:** [https://github.com/yasinULLAH/muftiSB](https://github.com/yasinULLAH/muftiSB)

</div>

<!-- DOWNLOADS:START -->
## 📥 Download the App / ایپ ڈاؤن لوڈ کریں

Latest release: [v1.0.18](https://github.com/yasinULLAH/muftiSB/releases/tag/v1.0.18)

| Download | Platform | What it is |
|---|---|---|
| [**Maktaba-v1.0.18-offline.apk**](https://github.com/yasinULLAH/muftiSB/releases/download/v1.0.18/Maktaba-v1.0.18-offline.apk) | Android | **Offline APK** - the full app and all 19 books are inside the file. Works with no internet, ever. Install the newer APK to update (your data is kept). |
| [**Maktaba-live.apk**](https://github.com/yasinULLAH/muftiSB/releases/latest/download/Maktaba-live.apk) | Android | **Live APK** - install once and forget. Needs internet only for the first launch, then updates itself from the web. **Recommended for daily use.** |
| [**Maktaba-portable.exe**](https://github.com/yasinULLAH/muftiSB/releases/latest/download/Maktaba-portable.exe) | Windows 10 / 11 | **Portable EXE** - a single file, no installer, works offline, runs from a USB stick. |
| [**Open in browser (PWA)**](https://yasinullah.github.io/muftiSB/) | Any device | Open the live web app, then use *Install app* / *Add to Home screen*. Works offline after the first visit. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/muftiSB/releases/download/v1.0.18/SHA256SUMS.txt) | All | SHA-256 checksums to verify your download. |

**Which one should I pick?**

- **Live APK** is the best daily driver. After the first launch with internet, its service worker caches the app so it keeps working offline, and every new version arrives automatically on the next launch. Open *Data & Settings* and tap *Download Everything for Offline Use* to keep all 3,627 page scans on the phone as well (about 390 MB).
- **Offline APK** is a frozen copy for archives and for phones that will never see the internet. To update it, install the newer offline APK over the old one.
- Both APKs are signed with the same permanent release key, so each one installs over its own older versions without uninstalling and without losing data. The Live APK is a **separate Android app** (package `.live`): its data is not shared with the Offline APK, so use *Backup / Restore* in the app to move your notes and bookmarks between them.
- If an update is not visible yet, GitHub Pages may need about 10 minutes - fully close and reopen the app once.
- If an Android installer (for example Infinix XOS) hangs on *Installing...*, temporarily turn **Play Protect off** while installing.
- Windows SmartScreen may warn about the unsigned EXE: click *More info*, then *Run anyway*.
<!-- DOWNLOADS:END -->

---

## 📑 Table of Contents / فہرستِ مضامین

0. [Download & Install (APK / EXE)](#-download-the-app--ایپ-ڈاؤن-لوڈ-کریں)
1. [Overview (English & Urdu) / تعارف](#1-overview--تعارف)
2. [Complete Library Catalog (All 19 Books) / مکمل فہرستِ کتب](#2-complete-library-catalog-all-19-books--مکمل-فہرستِ-کتب)
3. [Architecture & Core Highlights / بنیادی خصوصیات اور ساخت](#3-architecture--core-highlights--بنیادی-خصوصیات-اور-ساخت)
4. [Complete Module-by-Module Documentation & App-Wide Effects / ہر ماڈیول کی مکمل تفصیل اور اثرات](#4-complete-module-by-module-documentation--app-wide-effects--ہر-ماڈیول-کی-مکمل-تفصیل)
   - [4.1 Navigation Shell & Responsive Layout](#41-navigation-shell--responsive-layout--نیویگیشن-اور-رسپانسیو-لے-آؤٹ)
   - [4.2 Library Home & Discovery Engine](#42-library-home--discovery-engine--لائبریری-ہوم-اور-کتب-کی-تلاش)
   - [4.3 Global 4-Language & Full-Text Search Engine](#43-global-4-language--full-text-search-engine--عالمی-4-لسانی-اور-مکمل-متن-کی-تلاش)
   - [4.4 Book Detail & Chapter Explorer](#44-book-detail--chapter-explorer--کتاب-کی-تفصیل-اور-فہرست)
   - [4.5 Dual-Mode Book Reader (Scan + Unicode Text)](#45-dual-mode-book-reader-scan--unicode-text--ڈوئل-موڈ-بک-ریڈر)
   - [4.6 Study Notes, Bookmarks, History & Scholarly Citations](#46-study-notes-bookmarks-history--scholarly-citations--نوٹس-بک-مارکس-ہسٹری-اور-حوالہ-جات)
   - [4.7 Data Connection (3-Tier Asset Resolver), Backup/Restore & Settings](#47-data-connection-3-tier-asset-resolver-backuprestore--settings--ڈیٹا-کنکشن-بیک-اپ-اور-سیٹنگز)
5. [Keyboard Shortcuts & Touch Gestures / کی-بورڈ شارٹ کٹس اور ٹچ اشارے](#5-keyboard-shortcuts--touch-gestures--کی-بورڈ-شارٹ-کٹس)
6. [Local Storage Persistence Map / براؤزر اسٹوریج کا نقشہ](#6-local-storage-persistence-map--ڈیٹا-محفوظ-کرنے-کا-نظام)
7. [Dataset Schema & Folder Structure / ڈیٹاسیٹ کی ساخت](#7-dataset-schema--folder-structure--ڈیٹاسیٹ-کی-ساخت)
8. [Deployment & Usage Guide / استعمال اور ہوسٹنگ کا طریقہ](#8-deployment--usage-guide--استعمال-کا-طریقہ)
9. [Senior-Engineer Audit & Fixes Summary / آڈٹ اور اصلاحات کا خلاصہ](#9-senior-engineer-audit--fixes-summary--آڈٹ-اور-اصلاحات)
10. [Credits & Support / تیاری اور رابطہ](#10-credits--support--تیاری-اور-رابطہ)

---

## 1. Overview / تعارف

### English
**Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib** is a self-contained, single-file HTML5 digital library and research application built to modern Material-3 and mobile-first (React-Native-like on mobile) UX standards. It provides instant access to **19 verified works** of Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh), pairing **3,627 high-speed WebP scanned pages** with **3,610 pages of full Unicode text (6,156,439 characters)** and **1,077 Table of Contents (TOC) entries translated into all 4 languages**: Urdu, English, Arabic, and pure-ASCII Roman Urdu.

The application runs **100% client-side** with zero backend server required. It works immediately as a standalone file (embedded catalog, covers, 4-language TOC, and excerpts) and seamlessly unlocks full scanned WebP pages and full-book Unicode text via its **3-Tier Asset Resolver**:
1. **Local Folder Mount** (works offline from `file://` or any browser via folder picker),
2. **Relative `./maktaba/` Auto-Resolution** (when served over HTTP/HTTPS alongside the `maktaba/` folder), or
3. **Custom Remote Base URL** (CDN, GitHub Pages, Cloudflare R2, or static hosting).

### اردو تعارف
**مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ** ایک مکمل، جدید، اور موبائل فرسٹ ڈیجیٹل لائبریری ویب ایپلیکیشن ہے جو موبائل پر بالکل ایک نیٹو ایپ (React Native کی طرح) اور کمپیوٹر پر ایک پیشہ ورانہ ریسرچ پورٹل کی طرح کام کرتی ہے۔ اس میں حضرت مفتی صاحب کی **19 مستند کتب**، **3,627 تیز رفتار ویب پی (WebP) اسکین صفحات**، **3,610 یونیکوڈ متن کے صفحات (61 لاکھ 56 ہزار سے زائد حروف)**، اور **1,077 عناوین کی فہرست** شامل ہے جو بیک وقت **چار زبانوں** (اردو، انگریزی، عربی، اور رومن اردو) میں دستیاب ہے۔

یہ ایپ مکمل طور پر براؤزر میں چلتی ہے اور اسے کسی پیچیدہ سرور یا ڈیٹابیس کی ضرورت نہیں۔ آپ اسے آف لائن اپنے کمپیوٹر یا موبائل سے فولڈر منسلک (Mount Folder) کر کے بھی چلا سکتے ہیں اور کسی بھی ویب ہوسٹنگ پر اپلوڈ کر کے آن لائن بھی استعمال کر سکتے ہیں۔

---

## 2. Complete Library Catalog (All 19 Books) / مکمل فہرستِ کتب

| # | Urdu Title / اردو نام | English Title | Category / زمرہ | Lang | Pages | TOC |
|---:|---|---|---|---:|---:|---:|
| 1 | آئینہ ایمان | Aaina-i-Iman (The Mirror of Faith) | Aqeedah | UR | 150 | 91 |
| 2 | عقیدہ اور عقیدت | Aqida Aur Aqidat | Aqeedah | UR | 248 | 67 |
| 3 | دہریت سے اسلام تک (انگریزی ترجمہ) | Atheism to Islam | Dawah & Apologetics | EN | 126 | 129 |
| 4 | دہریت سے اسلام کی طرف | Dahriyyat Se Islam Ki Taraf (Urdu) | Dawah & Apologetics | UR | 203 | 76 |
| 5 | حج و عمرہ اور اُن کا آسان و مختصر طریقہ | Hajj and Umrah: An Easy and Concise Guide | Fiqh | UR | 77 | 38 |
| 6 | ایمانی صفات (جلد اول) | Imani Sifaat (Volume 1) | Tasawwuf & Islah | UR | 551 | 33 |
| 7 | ایمانی صفات (جلد دوم) | Imani Sifaat (Volume 2) | Tasawwuf & Islah | UR | 521 | 39 |
| 8 | اصلاحی مجالس | Islahi Majalis (Gatherings of Spiritual Reformation) | Tasawwuf & Islah | UR | 194 | 183 |
| 9 | اسلام اور آج کا مسلمان | Islam and Today's Muslim | Tasawwuf & Islah | UR | 17 | 12 |
| 10 | اسلام کے نام پر روحِ اسلام کو مٹانے کی شیطانی سازشیں | Satanic Conspiracies to Erase the Spirit of Islam | Aqeedah | UR | 32 | 38 |
| 11 | کتاب الحیض | Kitab-ul-Haidh | Fiqh | UR | 167 | 48 |
| 12 | کتاب النکاح | Kitab-ul-Nikah (The Book of Marriage) | Fiqh | UR | 126 | 39 |
| 13 | کتاب القسم | Kitab-ul-Qasam | Fiqh | UR | 101 | 80 |
| 14 | کتاب الطلاق | Kitab-ul-Talaq (The Book of Divorce) | Fiqh | UR | 242 | 101 |
| 15 | مُنَاجَاةُ الْفَقِيرِ إِلَى مَوْلَاهُ الْغَنِيِّ الْخَبِيرِ (انگریزی) | Munajat-ul-Faqeer (English) | Dua & Azkar | EN-AR | 154 | 12 |
| 16 | مُنَاجَاةُ الْفَقِيرِ إِلَى مَوْلَاهُ الْغَنِيِّ الْخَبِيرِ (اردو) | Munajat-ul-Faqeer (Urdu) | Dua & Azkar | UR-AR | 207 | 12 |
| 17 | راہِ محبت | Raah-i-Mohabbat (The Path of Love) | Tasawwuf & Islah | UR | 74 | 44 |
| 18 | رد جمہوریت | Radd-e-Jamhooriyat (Refutation of Democracy) | Islamic Political Thought | UR | 25 | 12 |
| 19 | ذکر اللہ کے فضائل و مسائل | Zikrullah Kay Fazail Wa Masail | Dua & Azkar | UR | 412 | 23 |
| **Total** | **19 Books** | **6 Categories** | **UR / EN / AR / Roman UR** | — | **3,627** | **1,077** |

---

## 3. Architecture & Core Highlights / بنیادی خصوصیات اور ساخت

- **Single-File Production Build (`index.html`)**: All HTML, CSS, SVG vector icons (zero Unicode emojis in UI), JavaScript logic, 19 book covers (base64 WebP thumbnails), and all 1,077 4-language TOC entries are self-contained.
- **Mobile-First App Shell**: Full `100dvh` viewport layout with safe-area padding, bottom tab bar on mobile (`Library`, `Search`, `Saved`, `Settings`), and a collapsible left navigation rail on desktop (collapsed state persisted in `localStorage`).
- **White-Theme-First Design + Dark & Auto Modes**: Clean scholarly light theme by default, with one-tap Light / Dark / System Auto theme switching.
- **4-Language Display Switcher (`اردو` / `English` / `العربية` / `Roman Urdu`)**: Switching display language updates primary and secondary book titles, TOC headings, RTL/LTR typography, and search presentation across the entire app instantly.
- **Subtle Web Audio SFX**: Synthesized UI click and page-turn feedback with a dedicated Enable/Disable toggle and 0–100% volume slider (zero background music, zero external audio files).
- **100% Privacy-First Local Persistence**: All bookmarks, study notes, reading progress, recent searches, and preferences live locally in the user's browser with full JSON Export/Import Backup.

---

## 4. Complete Module-by-Module Documentation & App-Wide Effects / ہر ماڈیول کی مکمل تفصیل

### 4.1 Navigation Shell & Responsive Layout / نیویگیشن اور رسپانسیو لے آؤٹ

| Control / Element | What It Does (English) | کام اور ایپ پر اثر (اردو) |
|---|---|---|
| **Desktop Sidebar (`#desktopSidebar`) & Collapse Toggle (`#btnCollapseSidebar`)** | Switches between the 4 main views (`Library`, `4-Lang Search`, `Saved & History`, `Data & Settings`). Collapses to an icon-only rail on desktop; saved to `maktaba_sidebarCollapsed`. | کمپیوٹر پر بائیں جانب مینو دکھاتا ہے اور بٹن دبانے پر اسے سمیٹ یا کھول دیتا ہے تاکہ مطالعہ کے لیے زیادہ جگہ ملے۔ |
| **Mobile Bottom Tab Bar (`#mobileBottomNav`)** | Native-app-style fixed bottom navigation bar on mobile/tablet screens for thumb-friendly switching between all 4 views. | موبائل اسکرین پر نیچے کی جانب ایپ بار دکھاتا ہے جس سے ایک انگلی سے تمام حصوں میں جایا جا سکتا ہے۔ |
| **Top Bar Back Button (`#btnTopBack`)** | Appears automatically inside Book Detail view to return cleanly to the previous view (`Library`, `Search`, or `Saved`). | کتاب کی تفصیل والے صفحے پر ظاہر ہوتا ہے تاکہ صارف آسانی سے پچھلی اسکرین پر واپس آ سکے۔ |
| **Display Language Selector (`#langSelectTop`)** | Switches app-wide display language (`ur`, `en`, `ar`, `ru`). Immediately re-renders Library cards, Book Detail, Search results, Saved items, and Reader headers; persists in `maktaba_displayLang`. | پوری ایپ کے کتابوں کے نام اور فہرستِ مضامین کو فوراً منتخب کردہ زبان (اردو، انگریزی، عربی یا رومن اردو) میں تبدیل کر دیتا ہے۔ |
| **Mount Folder Button (`#btnTopFolder` / `#btnSidebarConnect`)** | Opens the folder picker (`webkitdirectory`) so users can attach the local `maktaba/` folder. Updates badge status across top bar, sidebar, Settings, and immediately unlocks all 3,627 WebP scans and full Unicode text in the Reader & Full-Text Search. | مقامی `maktaba` فولڈر کو ایپ سے جوڑتا ہے۔ فولڈر جڑتے ہی تمام 3,627 اسکین صفحات اور مکمل یونیکوڈ متن فوری کھل جاتا ہے۔ |
| **Theme Toggle (`#btnThemeToggle`)** | Toggles between Light and Dark theme immediately (`data-theme` attribute on `<html>`), persisted in `maktaba_theme`. | دن (سفید) اور رات (سیاہ) کے تھیم کو فوری تبدیل کرتا ہے۔ |

---

### 4.2 Library Home & Discovery Engine / لائبریری ہوم اور کتب کی تلاش

- **Hero Metrics Card**: Displays live verified totals (`19 Books`, `3,627 Pages`, `1,077 4-Lang TOC`).
- **Continue Reading Banner (`#continueReadingWrap`)**: Automatically appears as soon as the user reads any page in any book. Shows the most recently read book, exact page number, percentage progress bar, and one-tap **Resume** button. Updates automatically every time a page is turned in the Reader.
- **Quick Library Filter & Jump to TOC Search (`#libSearchInput`, `#btnOpenGlobalSearch`)**:
  - Typing filters the 19 book cards live across all 4 language titles, subtitles, and categories.
  - Pressing **Enter** or clicking **TOC Search** carries the exact query straight into the Global 4-Language Search view and runs it immediately.
- **Category Filter Pills (`#categoryPills`)**: Filters books by `All`, `Aqeedah`, `Dawah & Apologetics`, `Fiqh`, `Tasawwuf & Islah`, `Dua & Azkar`, and `Islamic Political Thought`.
- **Book Language Filter (`#libLangFilter`)**: Filters by `All Langs`, `Urdu`, `English`, or `Bilingual (AR)`.
- **Sort Selector (`#libSortSelect`)**: Sorts books by `Default`, `Most Pages`, `Fewest Pages`, `Most TOC Headings`, or `Title A–Z` (persisted in `maktaba_libSort`).
- **Grid / List View Toggle (`#btnToggleLayout`)**: Switches the catalog between responsive multi-column Cover Grid and compact horizontal List View (persisted in `maktaba_libLayout`).
- **Per-Book Quick Bookmark (`data-bm-book`)**: Clicking the bookmark icon on any book card immediately toggles it in `Bookmarked Books`, updates the card icon state, and syncs with the `Saved & History` view.

---

### 4.3 Global 4-Language & Full-Text Search Engine / عالمی 4-لسانی اور مکمل متن کی تلاش

- **Cross-Script Intelligent Normalization (`normText`)**: Strips Arabic/Urdu diacritics (زیر، زبر، پیش، شد), unifies Alef variants (`أ إ آ ٱ` → `ا`), Yeh variants (`ى ي ی` → `ی`), Heh variants (`ة ہ ھ` → `ہ`), Kaf variants (`ك ک` → `ک`), and punctuation — so searching in Urdu, Arabic, English, or Roman Urdu matches accurately even with spelling variations.
- **Debounced Relevance-Ranked Search (120ms)**: Ranks exact title/heading hits above prefix and substring matches across all **1,077 4-language TOC entries**.
- **Safe Raw-Text Highlighter (`highlightMatch`)**: Highlights matched terms on raw strings *before* HTML escaping, preventing broken HTML entities or XSS.
- **Quick Topic Chips (`#quickTopicsWrap`)**: One-tap scholarly starter queries (`Tawhid / توحید`, `Talaq / طلاق`, `Nikah / نکاح`, `Zikr / ذکر اللہ`, `Hajj / حج`, `Akhlaq / اخلاق`, `Shirk / شرک`, `Atheism / دہریت`, `Iman / ایمان`).
- **Recent Searches (`#recentSearchesWrap`)**: Automatically saves the last 8 queries to `maktaba_recentSearches` with one-tap re-run and a **Clear** button.
- **Search Language Scope (`#searchLangPills`)**: Filter search across `All 4 Languages`, `اردو`, `English`, `العربية`, or `Roman Urdu`.
- **Book Scope Filter (`#searchBookFilter`)**: Restrict search to `All 19 Books` or any single specific book.
- **Full-Text Body Search Toggle (`#chkFullTextSearch`)**: When enabled (and books are mounted locally or served via HTTP/URL), scans the full **6.16M-character Unicode body text** across all loaded pages and shows context snippets with direct **Jump to Page (Text Mode)** links.
- **Direct Reader Jump**: Clicking any TOC result opens that exact book at the exact PDF page in the Reader; clicking any full-text match opens that exact page directly in Unicode Text Mode.

---

### 4.4 Book Detail & Chapter Explorer / کتاب کی تفصیل اور فہرست

- **Full Book Header**: Displays high-resolution cover thumbnail, primary & secondary titles (in active display language), author (`Hazrat Mufti Syed Mukhtaruddin Shah Sahib`), category badge, total page count, TOC entry count, and reading progress bar if started.
- **Primary Action Bar**:
  - **Read Scan (`#btnDetailRead`)**: Opens the Book Reader in Scan Mode at the user's last read page (or page 1).
  - **Read Unicode Text (`#btnDetailReadText`)**: Opens the Book Reader directly in Unicode Text Mode.
  - **Bookmark Book (`#btnDetailBm`)**: Toggles the book in `Bookmarked Books` (syncs with Library & Saved views).
  - **Cite Book (`#btnDetailCite`)**: Opens the Scholarly Citation Modal for the book.
- **Book-Scoped TOC Filter (`#detailTocFilter`)**: Filters the book's entire Table of Contents in real time across all 4 languages (Urdu, English, Arabic, Roman Urdu) and displays both the **Printed Book Page** and **PDF Page** for each heading. Clicking any heading jumps straight into the Reader on that page.

---

### 4.5 Dual-Mode Book Reader (Scan + Unicode Text) / ڈوئل موڈ بک ریڈر

The full-screen overlay Reader (`#readerOverlay`) is engineered for comfortable long-form study on both phones and desktops:

- **Scan Mode (`#btnModeScan`)**: Displays crisp, fast-loading WebP scans (`pages/page-XXXX.webp`) with pinch/button zoom (`60%` to `220%`), horizontal/vertical pan, and **Night Scan Invert (`#btnToggleNightInvert`)** which softly inverts black-on-white paper scans for comfortable low-light reading.
- **Unicode Text Mode (`#btnModeText`)**: Displays full searchable, selectable Unicode page text (`book.json` pages or embedded sample excerpts) with:
  - **3 Reading Paper Themes**: `White`, `Sepia`, and `Dark` (`maktaba_readerPaper`),
  - **Font Switcher (`#btnToggleTextFont`)**: Switch between **Naskh** (`Noto Naskh Arabic`) and **Nastaliq** (`Noto Nastaliq Urdu`) persisted in `maktaba_readerTextFont`,
  - **Zoom Scaling (`#btnZoomOut` / `#btnZoomIn`)**: Smoothly scales font size in Text Mode and image width in Scan Mode (`maktaba_readerZoom`),
  - **One-Click Copy Page Text (`#btnCopyPageText`)** with sandbox-safe clipboard fallback,
  - **Download Page `.txt` (`#btnDownloadPageText`)** for offline quoting/research.
- **RTL-Aware Navigation**:
  - For Urdu/Arabic (RTL) books, **Next Page** is on the left and **Previous Page** is on the right (matching physical Urdu/Arabic book turning). Touch swipes and Left/Right arrow keys automatically invert direction for RTL vs. LTR books.
- **Interactive Page Scrubber & Direct Page Jump Modal (`#pageScrubber`, `#btnOpenPageJump`, `#jumpModal`)**:
  - Drag the slider to scrub smoothly to any page.
  - Tap the page badge (`Page X / Y`) to open the **Jump to Page Modal**, supporting both **PDF Page** and **Printed Book Page** (automatically applying each book's verified `page_offset`).
- **Immersive Distraction-Free Mode (`#btnToggleImmersive`, `#btnExitImmersive`)**: Hides top header, options bar, and bottom scrubber for maximum reading space; a floating **Exit Fullscreen** pill restores controls cleanly.
- **In-Reader Slide-Over TOC Drawer (`#tocDrawer`)**: Browse and filter the current book's 4-language TOC without leaving the page, highlighting the active section.
- **Graceful Scan Fallback (`renderScanFallback`)**: If WebP scans aren't mounted yet (e.g. standalone file opened directly), displays a clean fallback card with one-tap **Mount Local Folder** and **Switch to Unicode Text** buttons.

---

### 4.6 Study Notes, Bookmarks, History & Scholarly Citations / نوٹس، بک مارکس، ہسٹری اور حوالہ جات

- **Per-Page Study Notes (`#btnReaderNote`, `#noteModal`)**:
  - Attach personal notes to any `(book, page)` pair. A subtle teal dot (`#readerNoteDot`) appears on the Note button whenever the current page has a saved note.
  - Supports Create, Edit, and Delete; persisted in `maktaba_notes` and browsable centrally in `Saved & History → Study Notes`.
- **Per-Page Bookmarks (`#btnReaderBookmark`)**:
  - Bookmark any page (with automatic chapter/heading label). Persisted in `maktaba_bookmarkedPages` and managed in `Saved & History → Saved Pages`.
- **Scholarly Citation Generator (`#btnReaderCite`, `#citeModal`)**:
  - Generates ready-to-copy citations for the current book & exact page (including printed page number when available) in **3 formats**: **English (Academic)**, **Urdu (اردو حوالہ)**, and **Arabic (مرجع عربي)**, each with a one-click Copy button.
- **Saved & History Hub (`#viewSaved`)**:
  - Live summary bar showing counts of Bookmarked Books, Saved Pages, Study Notes, and Reading History.
  - 4 dedicated tabs: **Bookmarked Books**, **Saved Pages**, **Study Notes**, and **History** — each with direct jump-to-page links and clean delete/remove controls.

---

### 4.7 Data Connection (3-Tier Asset Resolver), Backup/Restore & Settings / ڈیٹا کنکشن، بیک اپ اور سیٹنگز

- **3-Tier Asset Resolver**:
  1. **Local Mounted Folder (`handleFolderFiles`)**: Mount your unzipped `maktaba/` folder once per browser session; indexes all `pages/*.webp` and `book.json` files in memory and safely revokes prior `URL.createObjectURL` handles on remount or clear to prevent memory leaks.
  2. **Automatic Relative `./maktaba/` Resolution**: When hosted on any web server (`http://` or `https://`), automatically fetches `./maktaba/books/<slug>/pages/page-XXXX.webp` and `book.json` with zero configuration.
  3. **Custom Remote Base URL (`#inputBaseUrl`, `#btnSaveBaseUrl`)**: Point the app to any external static host/CDN hosting the `maktaba/` folder.
- **Appearance & Audio Controls**:
  - Theme selector: `Light (Default)`, `Dark`, `Auto`.
  - SFX Toggle (`#btnToggleSfx`) & Volume Slider (`#sfxVolume`, 0–100%).
- **Export / Import Backup (`#btnExportBackup`, `#btnImportBackup`)**:
  - **Export Backup JSON**: Downloads a dated JSON file (`maktaba-backup-YYYY-MM-DD.json`) containing all bookmarked books, saved pages, study notes, reading history, recent searches, and settings.
  - **Import Backup JSON**: Validates and restores a previously exported backup, immediately refreshing all views and preferences.
- **Keyboard Shortcuts Guide (`#btnShowShortcuts`, `#shortcutsModal`)**: Opens an interactive reference sheet of all keyboard shortcuts.
- **Clear All Local Data (`#btnRequestClearData`, `#confirmModal`)**: In-page confirmation modal (never uses blocked `window.confirm()`) that cleanly resets bookmarks, notes, and reading history.

---

## 5. Keyboard Shortcuts & Touch Gestures / کی-بورڈ شارٹ کٹس اور ٹچ اشارے

| Shortcut / Gesture | Action (English) | کام (اردو) |
|---|---|---|
| `/` | Focus Global 4-Language Search (outside inputs) | عالمی 4-لسانی سرچ کھولنا |
| `Left Arrow` / `Right Arrow` | Next / Previous page in Reader (automatically RTL-aware) | اگلا یا پچھلا صفحہ (اردو/عربی سمت کے مطابق) |
| `T` | Toggle Table of Contents Drawer in Reader | فہرستِ مضامین کھولنا / بند کرنا |
| `B` | Toggle Bookmark on Current Page | موجودہ صفحے کو بک مارک کرنا |
| `M` | Switch between Scan Mode and Unicode Text Mode | اسکین اور یونیکوڈ متن کے درمیان تبدیلی |
| `Esc` | Close active Modal, TOC Drawer, or Reader | کھلی ہوئی ونڈو یا ریڈر بند کرنا |
| **Swipe Left / Right** (Touch) | Turn pages naturally (RTL-aware) on mobile/tablet | موبائل پر انگلی پھیر کر صفحہ پلٹنا |

---

## 6. Local Storage Persistence Map / براؤزر اسٹوریج کا نقشہ

All keys are prefixed with `maktaba_` and wrapped in safe `try/catch` guards:

| Key | Purpose |
|---|---|
| `maktaba_displayLang` | Active display language (`ur`, `en`, `ar`, `ru`) |
| `maktaba_theme` | Theme preference (`light`, `dark`, `auto`) |
| `maktaba_sidebarCollapsed` | Desktop sidebar collapsed state (`true` / `false`) |
| `maktaba_libLayout` | Library catalog view (`grid` / `list`) |
| `maktaba_libSort` | Library sort order (`default`, `pages_desc`, `pages_asc`, `toc_desc`, `title_asc`) |
| `maktaba_baseUrl` | Optional custom remote `maktaba/` base URL |
| `maktaba_sfxEnabled` / `maktaba_sfxVolume` | UI sound effects toggle and volume (`0.0`–`1.0`) |
| `maktaba_readerPaper` | Unicode text paper theme (`white`, `sepia`, `dark`) |
| `maktaba_readerZoom` | Reader zoom percentage (`60`–`220`) |
| `maktaba_readerNightInvert` | Night scan invert toggle (`true` / `false`) |
| `maktaba_readerTextFont` | Urdu/Arabic text font (`naskh` / `nastaliq`) |
| `maktaba_bookmarkedBooks` | Array of bookmarked book slugs |
| `maktaba_bookmarkedPages` | Array of `{ slug, page, label, ts }` saved pages |
| `maktaba_notes` | Map of `"slug:page"` → `{ slug, page, text, ts }` study notes |
| `maktaba_history` | Map of `slug` → `{ page, total, ts }` reading progress |
| `maktaba_recentSearches` | Last 8 search queries |

---

## 7. Dataset Schema & Folder Structure / ڈیٹاسیٹ کی ساخت

```text
maktaba-release/
├── index.html                      # Audited single-file production web app
└── maktaba/
    ├── catalog.json                # Master metadata for all 19 books (4-lang titles, offsets, stats)
    ├── toc_index.json              # All 1,077 verified headings in Urdu, English, Arabic & Roman Urdu
    ├── README.md                   # Dataset schema & integration reference
    └── books/
        └── <book-slug>/
            ├── book.json           # Full metadata, 4-lang TOC, headings_by_page & per-page Unicode text
            ├── full_text.txt       # Page-marked plain Unicode text of the entire book
            ├── cover.webp          # Web-optimized cover image
            └── pages/
                ├── page-0001.webp
                └── ...
```

---

## 8. Deployment & Usage Guide / استعمال اور ہوسٹنگ کا طریقہ

### Option 0 — Instant Live Online Access (GitHub Pages)
Open the live hosted library directly in any mobile or desktop browser with zero setup:
- **Live App:** [https://yasinullah.github.io/muftiSB/](https://yasinullah.github.io/muftiSB/)
- **Source Repository:** [https://github.com/yasinULLAH/muftiSB](https://github.com/yasinULLAH/muftiSB)
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/muftiSB/maktaba` (also available via the one-click **Use GitHub Pages** button in **Data & Settings** when running `index.html` locally).

To clone locally:
```bash
git clone https://github.com/yasinULLAH/muftiSB.git
cd muftiSB
python3 -m http.server 8080
```

### Option A — Instant Offline Use (Zero Installation)
1. Unzip `maktaba_mufti_mukhtaruddin_final_complete.zip`.
2. Double-click `index.html` to open it in Chrome, Edge, Safari, or Firefox.
3. Click **Mount Folder** (top bar or sidebar) and select the unzipped `maktaba` folder — all 3,627 WebP pages and full-book Unicode search unlock immediately offline.

### Option B — Local Web Server (Automatic Zero-Click Asset Loading)
Run any static server in the unzipped folder:
```bash
python3 -m http.server 8080
```
Then open `http://localhost:8080/index.html`. The app automatically detects `./maktaba/` and loads scans and Unicode text with zero extra clicks.

### Option C — Static Web Hosting (GitHub Pages, Netlify, Vercel, Cloudflare Pages, cPanel)
Upload `index.html` and the `maktaba/` folder together to your hosting root. Everything runs statically with zero PHP, Node, or database setup.

---

## 9. Senior-Engineer Audit & Fixes Summary / آڈٹ اور اصلاحات کا خلاصہ

During the full production audit, the following root-cause bugs and edge cases were identified and permanently fixed:
1. **Safe Search Highlighter**: Rewrote `highlightMatch()` to locate matches on raw text *before* HTML escaping, preventing corrupted entities and unsafe markup injection.
2. **RTL-Aware Pagination & Swipes**: Synchronized touch swipe directions, Left/Right keyboard arrows, and Next/Prev button placement with each book's reading direction (`rtl` vs `ltr`).
3. **Object URL Memory Management**: Added proper `URL.revokeObjectURL()` cleanup when remounting or clearing a local folder, plus `folderInput.value = ''` reset so re-selecting the same folder triggers reliably.
4. **3-Tier Asset Resolution & Scan `onerror` Fallback**: Prevented broken image placeholders when viewing standalone without a server by cleanly falling back to an interactive Mount Folder / Switch to Text prompt.
5. **120ms Debounced Relevance Ranking**: Eliminated keystroke lag during rapid typing across 1,077 TOC entries and multi-megabyte full-text datasets.
6. **Sandbox-Safe Clipboard & Modals**: Replaced all native browser dialogs with accessible in-page modals and added `execCommand('copy')` fallback alongside `navigator.clipboard`.
7. **Zero Console Errors Verified**: Confirmed via automated static checks (`check_web_app.py`) and live headless browser render verification.

---

## 10. Credits & Support / تیاری اور رابطہ

<div align="center">

**Developed by Yasin Ullah — Bannu Software Solutions**  
📱 WhatsApp: `0336-1593533`

*Dedicated to preserving and making authentic Islamic scholarship accessible worldwide.*

</div>

---

## 🤲 Dua for Acceptance | دعائے قبولیت و التجا

> **وَإِذْ يَرْفَعُ إِبْرَاهِيمُ الْقَوَاعِدَ مِنَ الْبَيْتِ وَإِسْمَاعِيلُ رَبَّنَا تَقَبَّلْ مِنَّا ۖ إِنَّكَ أَنتَ السَّمِيعُ الْعَلِيمُ**
>
> *"Wa idh yarfa'u Ibrāhīmu al-qawā'ida mina al-bayti wa Ismā'īl, Rabbanā taqabbal minnā innaka anta as-Samī'u al-'Alīm."*
>
> **English Translation:** "And [mention] when Ibrāhīm was raising the foundations of the House and Ismā'īl, [saying], 'Our Lord, accept [this] from us. Indeed, You are the Hearing, the Knowing.'" — **Surah Al-Baqarah 2:127**
>
> **اردو ترجمہ:** "اور (وہ وقت بھی یاد کرو) جب ابراہیم (علیہ السلام) اور اسماعیل (علیہ السلام) بیت اللہ کی بنیادیں اٹھا رہے تھے (اور دعا مانگ رہے تھے کہ) **اے ہمارے رب! ہم سے (یہ خدمت) قبول فرما لے، بے شک تو ہی خوب سننے والا، خوب جاننے والا ہے۔**" — **سورۃ البقرۃ ۲:۱۲۷**

**عاجزانہ التجا و دعا (Urdu):**

یا اللہ! یا ارحم الراحمین! یا اکرم الاکرمین! اے ہمارے خالق و مالک، اے بے سہاروں کے سہارے اور اے ٹوٹے دلوں کے ملجا و ماویٰ!

ہم نہایت عاجزی، انکساری، شرمندگی اور شکستہ دلی کے ساتھ تیرے درِ اقدس پر ہاتھ پھیلائے کھڑے ہیں۔ ہماری کوئی اوقات نہیں، ہماری کوئی حیثیت نہیں، نہ ہمارا علم تیرے لائق ہے اور نہ ہماری یہ ٹوٹی پھوٹی محنت تیری عظمت کے شایانِ شان ہے — اگر تیرا فضل و کرم شاملِ حال نہ ہو تو ہم کچھ بھی نہیں۔ یا اللہ! جیسے تو نے سیدنا ابراہیم اور سیدنا اسماعیل علیہما السلام کی اس دعا کو شرفِ قبولیت بخشا تھا، آج اسی سنتِ ابراہیمی کے صدقے، اپنے پیارے حبیب حضرت محمد مصطفیٰ ﷺ کے طفیل، اپنی بے پایاں رحمت سے ہماری اس ناچیز سی کوشش، اس پروجیکٹ اور اس ادنیٰ سی خدمت کو اپنی بارگاہِ عالیہ میں شرفِ قبولیت عطا فرما۔

یا اللہ! اس کام کو ہم سے **قبولِ عامہ، قبولِ تامہ اور قبولِ دائمہ** عطا فرما۔ اسے ہر قسم کے ریا، دکھاوے، عُجب، تکبر، فخر اور نفسانی آمیزش سے پاک رکھ، اور اسے صرف اور صرف اپنی خالص رضا کے لیے خالص بنا دے۔ یا اللہ! ہم سے اس کام کے دوران جو بھی کوتاہیاں، غلطیاں، لغزشیں اور کمی رہ گئی ہوں، تو اپنے عفو و درگزر سے انہیں معاف فرما اور اپنی قدرتِ کاملہ سے انہیں خیر اور نفع سے بدل دے۔

یا اللہ! اس کاوش کو قیامت تک آنے والی پوری امتِ مسلمہ کے لیے علمِ نافع، ہدایت، خیر اور برکت کا ذریعہ بنا دے۔ اسے ہمارے لیے، ہمارے والدین کے لیے، ہمارے اساتذہ، مشائخ، اہلِ خانہ، احباب اور ہر اس شخص کے لیے جس نے اس کام میں ذرہ برابر بھی حصہ لیا یا اس سے فائدہ اٹھایا، **صدقۂ جاریہ، ذخیرۂ آخرت، نجات کا سبب اور تیری رضا و جنت الفردوس میں بلندیِ درجات کا ذریعہ** بنا دے۔ یا اللہ! اس کی وجہ سے ہمیں کبھی مایوسی، تکلیف یا رسوائی نہ دکھا، بلکہ اس کے نور کو دنیا کے کونے کونے تک پہنچا دے اور مرنے کے بعد بھی ہماری قبروں میں اس کی ٹھنڈک اور روشنی پہنچاتا رہ۔

یا اللہ! ہمارے دلوں کو توڑ دے مگر اپنی یاد اور محبت سے جوڑ دے، ہمارے ہاتھوں سے صرف وہی کام لے جو تجھے پسند ہو، اور ہمارا خاتمہ ایمان، عافیت اور تیری مکمل رضا پر فرما۔ یا اللہ! تو ہی سننے والا ہے، تو ہی جاننے والا ہے، تیرے سوا ہمارا کوئی نہیں — پس تو اسے قبول فرما لے، قبول فرما لے، قبول فرما لے!

**آمِین، ثم آمِین، یا رب العالمین، برحمتک یا ارحم الراحمین۔**

**Heartfelt Arabic Supplication:**

*اللَّهُمَّ إِنَّا نَسْأَلُكَ بِذِلَّتِنَا وَعَجْزِنَا وَافْتِقَارِنَا إِلَيْكَ، وَبِاسْمِكَ الْأَعْظَمِ وَرَحْمَتِكَ الَّتِي وَسِعَتْ كُلَّ شَيْءٍ، أَنْ تَتَقَبَّلَ مِنَّا هَذَا الْعَمَلَ الْيَسِيرَ قَبُولًا عَامًّا تَامًّا دَائِمًا خَالِصًا لِوَجْهِكَ الْكَرِيمِ. اللَّهُمَّ اجْعَلْهُ عِلْمًا نَافِعًا، وَصَدَقَةً جَارِيَةً، وَذُخْرًا لَنَا وَلِوَالِدَيْنَا وَلِمَشَايِخِنَا وَلِلْمُسْلِمِينَ أَجْمَعِينَ يَوْمَ لَا يَنْفَعُ مَالٌ وَلَا بَنُونَ إِلَّا مَنْ أَتَى اللَّهَ بِقَلْبٍ سَلِيمٍ. اللَّهُمَّ طَهِّرْ نِيَّاتِنَا مِنَ الرِّيَاءِ وَالْعُجْبِ وَالسُّمْعَةِ، وَاغْفِرْ تَقْصِيرَنَا وَزَلَّاتِنَا، وَانْفَعْ بِهِ عِبَادَكَ إِلَى يَوْمِ الدِّينِ، إِنَّكَ أَنْتَ السَّمِيعُ الْعَلِيمُ. آمِينَ يَا رَبَّ الْعَالَمِينَ.*

**Humble English Dua:**

*O Allah, Most Merciful of all who show mercy, we stand before You in utter humility, helplessness, and need — fully aware that our knowledge is small, our effort is imperfect, and we have nothing worthy of Your Majesty except Your boundless grace. Just as You accepted the supplication of Prophet Ibrahim and Prophet Ismail (peace be upon them), we beg You, for the sake of Your beloved Messenger ﷺ and Your infinite mercy, to accept this humble work from us with **complete, universal, and everlasting acceptance (Qabool-e-Aama, Taama, and Daima)**.*

*Purify our intentions from every trace of showing off, pride, or self-admiration, and make it purely for Your noble Countenance. Forgive every shortcoming, mistake, and oversight in it. Make it beneficial knowledge, a source of guidance for the Ummah until the Day of Judgment, and an enduring charity (Sadaqah Jariyah), a treasure for the Hereafter, and a means of forgiveness and elevation for us, our parents, our teachers, our elders, our families, and everyone who contributed to or benefited from it. Indeed, You alone are the All-Hearing, the All-Knowing. **Ameen, thumma Ameen, Ya Rabbal Alameen.***
