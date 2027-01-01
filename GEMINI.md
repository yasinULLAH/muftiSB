# GEMINI.md — Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (`muftiSB`)

> **Master project guide for future AI sessions and developers.** Read this before making edits, adding new books, rebuilding assets, syncing features from the twin app, or pushing updates.

---

## 1. Twin-App Architecture (CRITICAL — READ FIRST)

This project (`C:\phpserver\www\muftiSB`) and **`C:\phpserver\www\PeerZulfiqarSB`** (*Maktaba Khutbaat-e-Faqeer*) are **twin apps sharing the exact same frontend engine, UI, reader, search engine, M3 progress system, and PWA runtime-cache architecture** — built for two different Islamic scholars with completely separate corpora, identities, and namespaces. **More sibling apps/projects will be added in future using the same core app engine**, with only the data, author/person, branding, namespace, and a few configuration details changed.

| Shared Engine (Keep in Sync) | Project-Specific (NEVER Overwrite Across Apps) |
|---|---|
| `index.html` layout, CSS tokens, adaptive nav & mobile scroll-linked chrome | Author name, Urdu/English/Arabic titles & honorific context |
| Boot splash (`#bootSplash`) & streaming `app_data.js` loader | `localStorage` prefix (`maktaba_` vs `khutbaat_faqeer_`) |
| Material 3 global progress UI (`gprogTop`, `gprogChip`, inline cards) | `IndexedDB` DB name (`maktaba_offline_v1` vs `khutbaat_faqeer_offline_v1`) |
| Google-standard matan search (`matan_index.json.gz`, scoring, highlighting, snippets, synonym expansion) | Backup app slug & filename (`maktaba-mufti-mukhtaruddin` / `maktaba_backup_*.json`) |
| Rich-text matan formatter (`formatMatanPage()`, toggle & 3-step line spacing) | GitHub repo, GitHub Pages URL & hosted dataset URL |
| Quick reader toolbar, shortcuts, RTL touch swipe & pinch zoom | Android/Tauri identifier (`com.yasinullah.maktaba` vs `com.yasinullah.khutbaatfaqeer`) |
| `sw.js` v2 runtime-cache architecture (`pwa-cache-*` + `pwa-runtime-v1`) | Branding icons (`logo*.png`, `icon*.png`, `social-preview.png`) |
| Bilingual `offline.html` & `pwa-register.js` cooldown guard | `maktaba/` dataset, `catalog.json`, `toc_index.json`, `default_book_slug`, `QUICK_TOPICS` |
| `release.yml` bundling `app_data.js` into offline APK & embedded EXE | Matan author/publisher regex cues (e.g., `کربوغہ`/`مختار الدین` vs `بہاولپور`/`پیر ذوالفقار`) |

> [!IMPORTANT]
> **Ask before syncing (STRICT):** Whenever you make feature, UI, engine, bug-fix, or PWA updates in this app (`muftiSB`), **ALWAYS ask the user whether to apply the same updates to the twin/sibling app(s)** — currently `C:\phpserver\www\PeerZulfiqarSB`, plus any future sibling apps — before finishing. Do not silently mirror changes across apps; wait for the user's confirmation.
>
> Whenever upgrading features in **`PeerZulfiqarSB`** or **`muftiSB`**, port the shared app/engine changes to the twin app only when confirmed, while **strictly preserving** every project-specific column item above and verifying **0 cross-brand leftovers**. Keep the same ask-before-sync rule active for every future sibling app.

---

## 2. Project Identity & Non-Negotiable Rules

- **Project Name (Urdu):** مکتبہ حضرت مفتی سید مختار الدین شاہ صاحب رحمۃ اللہ علیہ
- **Project Name (English):** Maktaba Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh)
- **Project Name (Arabic):** مكتبة فضيلة المفتي السيد مختار الدين شاه رحمه الله تعالى
- **GitHub Repository:** `https://github.com/yasinULLAH/muftiSB`
- **GitHub Pages URL:** `https://yasinullah.github.io/muftiSB/`
- **Hosted Dataset Base URL:** `https://yasinullah.github.io/muftiSB/maktaba`
- **Twin Reference App:** `C:\phpserver\www\PeerZulfiqarSB`
- **Android / Tauri App ID:** `com.yasinullah.maktaba` (Live APK flavor: `com.yasinullah.maktaba.live`)
- **Storage Namespace:** `maktaba_` (`localStorage`) / `maktaba_offline_v1` (`IndexedDB`, store `files`)
- **PWA Cache Version:** `sw.js` `APP_VERSION = '1.0.21'` (`pwa-cache-1.0.21` + `pwa-runtime-v1`); `version.json` `version_code: 121`
- **Developer:** Yasin Ullah — Bannu Software Solutions (WhatsApp: `0336-1593533`)

### Rules (MUST Preserve)
1. **Honorific Rule:** Hazrat Mufti Syed Mukhtaruddin Shah Sahib has passed away. ALWAYS use **رحمۃ اللہ علیہ / Rahmatullahi Alayh / رحمه الله تعالى** in all UI, metadata, citations, and documentation. Never use *دامت برکاتہم* / *Damat Barakatuhum* for the author.
2. **UI Defaults:** Light (`white`) theme default, Urdu-default full RTL UI (`uiLang: 'ur'`) with English LTR toggle and 4-language content switcher (`اردو`, `English`, `العربية`, `Roman`). Pre-paint inline `<head>` script eliminates English→Urdu reload flash.
3. **Fonts & Icons:** `Calibri` default Urdu font (8 selectable Urdu/Arabic fonts in `fonts/`), local Tailwind CSS in `vendor/tailwind.css`, 100% inline SVG icons, subtle toggleable Web Audio SFX only.
4. **Zero-Build Frontend + Split Data:** Lean `index.html` (~389 KB) streams `app_data.js` (`window.__APP_DATA__`, ~645 KB) with `<script>` fallback for offline `file://` and instant reloads.
5. **Code Style:** Never add comments to code unless explicitly asked.
6. **Testing:** Lightweight checks only (`node --check`, JSON parse, gzip/size checks). No headless browser / E2E automation unless explicitly requested.
7. **GitHub Actions — Approval Only (STRICT):** `release.yml` and `sync-storage.yml` use `workflow_dispatch:` (manual approval-only). Never trigger them without explicit user approval in that turn.

---

## 3. Current Verified Corpus & App Status

| Metric | Value |
|---|---|
| **Books Included** | **19 Verified Islamic Books** (6 categories) |
| **Total Pages** | **3,627** WebP scans |
| **Non-Blank Text Pages** | **3,610 / 3,627** |
| **Clean Unicode Characters** | **6,156,439** (`0` `\ufffd` replacement chars) |
| **Core 4-Language TOC Entries** | **1,077** (`ur`, `en`, `ar`, `roman_ur` in `maktaba/toc_index.json`) |
| **Urdu Synonym Dictionary** | **280 groups / 732 terms** (`maktaba/search_synonyms.json` — generic Islamic/Fiqh/Tasawwuf terms) |
| **Auto-Loaded Matan Bundle** | **`maktaba/matan_index.json.gz`** — **2.48 MB** (`2,599,380` bytes, gzip-9; `10.13 MB` raw) |
| **Total WebP Scans Size** | **276.84 MB** (`0.27 GB`) |
| **Offline `.zip` Archives** | **282.79 MB** (19 archives in `maktaba/downloads/`) |
| **Default Offline Book** | `aaina-i-iman` (auto-downloads on first launch) |
| **Frontend Shell (`index.html`)** | **505.59 KB** (`505,593` bytes, `8,258` lines) |
| **Split App Data (`app_data.js`)** | **644.7 KB** (`660,199` bytes — 19 books, 19 covers, 1,077 TOC tuples, 280 synonym groups, 95 samples) |
| **Custom `QUICK_TOPICS`** | `Tawhid / توحید`, `Talaq / طلاق`, `Nikah / نکاح`, `Zikr / ذکر اللہ`, `Hajj / حج`, `Akhlaq / اخلاق`, `Shirk / شرک`, `Dua / دعا` |

---

## 4. Key Upgrades Synced from `PeerZulfiqarSB` (v1.0.20 Engine → `muftiSB` PWA v1.0.21)

1. **Split `app_data.js` + Visible Boot Splash (`#bootSplash`):** Cut `index.html` from `798 KB` → `389 KB`; streams `app_data.js` (`645 KB`) with live `%`, MB, MB/s, and ETA + `<script>` fallback.
2. **Pre-Paint `<head>` Script:** Eliminates English→Urdu reload flash and applies saved theme before first paint.
3. **Material 3 Global Progress System (`gprog`):** Top linear progress bar, floating pill chip (percentage, speed, ETA, cancel button), and inline progress cards across search, indexing, matan download, ZIP batching, and full-library caching.
4. **Google-Standard Matan Search + Auto-Loaded `2.48 MB` Bundle:** `maktaba/matan_index.json.gz` auto-loads in background via `DecompressionStream('gzip')`, caches in IndexedDB (`__matan_bundle_v1`), warms norms during idle time, applies **280 Urdu synonym groups**, ranks by exact phrase/repetition/proximity, highlights with diacritic-tolerant regex, builds smart snippets, and auto-scrolls inside the Matan reader tab.
5. **Rich-Text Matan Formatter (`formatMatanPage()`):** Structures Bismillah banners, Quranic ayahs, Arabic quotes, citations, honorific spans, Q&A/Faida/Mas'ala labels, headings, poetry/verse blocks, Hadith blockquotes, dot-leader TOC cards, front-matter metadata cards, and closing salutations, with **Rich Text On/Off** toggle and **3-step line spacing** (`compact` / `normal` / `spacious`).
6. **Quick Reader Toolbar:** First/Last Page, Zoom Out/Reset/In (`60%–220%`), Fit Width, Fit Screen, Rotate 90°, Night Scan Invert, Fullscreen/Immersive.
7. **PWA v2 Runtime Cache (`sw.js` `1.0.17`):** Lean shell precache (`pwa-cache-1.0.17`) + persistent runtime cache (`pwa-runtime-v1`, 600-entry LRU trim, fonts exempt), `/downloads/*.zip` bypass, network-first for navigations & `version.json`/`catalog.json`, cache-first for immutable assets including `app_data.js` and `matan_index.json.gz`.
8. **Bilingual `offline.html`:** Urdu RTL + English LTR dark-mode-aware offline fallback card.
9. **Backup / Restore v3.0 & Modal Safety:** Saves all 17 preferences (including `readerMatanRich` & `readerMatanSpacing`), `autoDownloadDone`, and offline books (auto re-download on restore). Confirmation modals stay strictly hidden until opened.
10. **CI Release Fix (`.github/workflows/release.yml`):** Explicitly copies `app_data.js` into both offline Android APK (`android/app/src/bundled/assets/app_data.js`) and embedded Tauri Windows EXE (`www/app_data.js`).
11. **v1.0.21 Feature Sync (`2027-01-01` from `PeerZulfiqarSB` v1.0.24–v1.0.27):** Matan line/paragraph/page quick copy toolbar; redesigned responsive modal dialogs, citation cards & TOC drawer; expanded keyboard shortcuts with searchable shortcut help; new settings controls for reading defaults, library/search defaults, storage & offline data, reduce motion, update check, and app install prompt. All muftiSB-specific identity, data, namespaces, URLs, and branding preserved (0 cross-brand leftovers).

---

## 5. Rebuild Pipeline

```powershell
python tools/finalize_dataset.py
python tools/build_matan_bundle.py
python tools/build_app_data.py
```

After rebuilding `app_data.js` or `matan_index.json.gz`, `tools/build_app_data.py` automatically updates both `var TOTAL = ...;` and the `matan_index.json.gz` fallback `Content-Length` inside `index.html`.

### Lightweight Verification
- `node --check` on extracted `<script>` blocks from `index.html`, plus `app_data.js`, `sw.js`, and `pwa-register.js`.
- Parse JSON files: `manifest.json`, `version.json`, `maktaba/catalog.json`, `maktaba/toc_index.json`, `maktaba/search_synonyms.json`, `src-tauri/tauri.conf.json`.
- Verify `maktaba/matan_index.json.gz` decompresses with all 19 books and matches `gzTotal`.
- Confirm **0** cross-brand strings from `PeerZulfiqarSB` appear in `index.html`, `sw.js`, `offline.html`, or `manifest.json`.
