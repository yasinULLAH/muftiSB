## Maktaba v1.0.17

Digital Islamic library of Hazrat Mufti Syed Mukhtaruddin Shah Sahib (Rahmatullahi Alayh): 19 books, 3,627 compact WebP scans, 6.16M+ Unicode characters, 4-language search, per-book offline downloads and complete backup. Everything runs on the device, with no account and no tracking.

**versionCode:** 117  |  **commit:** `d5ea0f4`  |  **built:** 2026-12-30 06:25 UTC

### Downloads

| File | Platform | What it is |
|---|---|---|
| [Maktaba-v1.0.17-offline.apk](https://github.com/yasinULLAH/muftiSB/releases/download/v1.0.17/Maktaba-v1.0.17-offline.apk) | Android | **Offline APK**: the full app and all books are inside the file, works with no internet ever. Install the newer APK to update (your data is kept). |
| [Maktaba-live.apk](https://github.com/yasinULLAH/muftiSB/releases/latest/download/Maktaba-live.apk) | Android | **Live APK**: install once and forget. Needs internet only for the first launch, then updates itself from the web. |
| [Maktaba-portable.exe](https://github.com/yasinULLAH/muftiSB/releases/latest/download/Maktaba-portable.exe) | Windows 10/11 | **Portable EXE**: one single file, no install, works offline, runs from a USB stick. |
| [SHA256SUMS.txt](https://github.com/yasinULLAH/muftiSB/releases/download/v1.0.17/SHA256SUMS.txt) | All | SHA-256 checksums of every file above. |

### What's changed

- feat: sync v1.0.20 engine (split app_data, matan bundle, M3 progress, rich-text, quick toolbar, runtime cache & GEMINI.md) (d5ea0f4)
- docs: add Urdu translation of Surah Al-Baqarah 2:127 (da378d3)
- docs: add humble Surah Al-Baqarah 2:127 dua for acceptance (2b3b580)
- ci: disable auto push/schedule trigger (approval-only workflow_dispatch) (7642561)
- docs: download links for v1.0.16 (03ce789)

### Which APK should I install?

- **Live APK is the recommended daily driver.** It opens [https://yasinullah.github.io/muftiSB/](https://yasinullah.github.io/muftiSB/). After the first launch with internet its service worker caches the app, so it keeps working offline, and new versions arrive automatically on the next launch. The Library tab has a Download and Offline manager to save one book, selected books, or all books, and automatically saves the default book for offline reading. Compact per-book .zip archives are available in the Library and Book Detail screens.
- **Offline APK** is the frozen, self-contained copy for archives and phones that will never see internet. Updating means installing the newer offline APK.
- If an update is not visible yet in the live APK, GitHub Pages may need about 10 minutes: fully close and reopen the app once.

### Install notes

- Both APKs are signed with the same permanent release key, so each one installs straight over its own older versions without uninstalling and without losing data.
- The live APK uses a separate package id (`.live`), so it is a **separate Android app**: its data is **not** shared with the offline APK, and both can live side by side. To move your notes, bookmarks, reading history, downloads and all app settings between them, use **Backup / Restore** in the app.
- If an OEM installer (for example Infinix XOS) hangs on "Installing..." for a valid APK, temporarily turn **Play Protect off** during the installation.
- Android may ask you to allow installs from your browser or file manager the first time.
- The portable EXE is not code-signed, so Windows SmartScreen may ask for confirmation: click **More info**, then **Run anyway**. It uses the WebView2 runtime that is already part of Windows 10/11.
- Verify downloads with `sha256sum -c SHA256SUMS.txt` (or `Get-FileHash` on Windows).
