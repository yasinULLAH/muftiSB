import os
import re

REPO = os.environ.get("GITHUB_REPOSITORY", "yasinULLAH/muftiSB")
VERSION = os.environ.get("VERSION", "")
TAG = os.environ.get("TAG", "")
APP = "Maktaba"
BASE = "https://github.com/%s/releases" % REPO
PAGES = "https://yasinullah.github.io/muftiSB/"

LIVE = "%s/latest/download/%s-live.apk" % (BASE, APP)
EXE = "%s/latest/download/%s-portable.exe" % (BASE, APP)
if VERSION and TAG:
    OFFLINE = "%s/download/%s/%s-v%s-offline.apk" % (BASE, TAG, APP, VERSION)
    OFFLINE_LABEL = "%s-v%s-offline.apk" % (APP, VERSION)
    RELEASE = "%s/tag/%s" % (BASE, TAG)
    SUMS = "%s/download/%s/SHA256SUMS.txt" % (BASE, TAG)
    STAMP = "Latest release: [v%s](%s)" % (VERSION, RELEASE)
else:
    OFFLINE = "%s/latest" % BASE
    OFFLINE_LABEL = "Offline APK (latest release)"
    SUMS = "%s/latest" % BASE
    STAMP = "Latest release: [all versions](%s)" % BASE

START = "<!-- DOWNLOADS:START -->"
END = "<!-- DOWNLOADS:END -->"


def english():
    return """%s
## 📥 Download the App / ایپ ڈاؤن لوڈ کریں

%s

| Download | Platform | What it is |
|---|---|---|
| [**%s**](%s) | Android | **Offline APK** - the full app and all 19 books are inside the file. Works with no internet, ever. Install the newer APK to update (your data is kept). |
| [**%s-live.apk**](%s) | Android | **Live APK** - install once and forget. Needs internet only for the first launch, then updates itself from the web. **Recommended for daily use.** |
| [**%s-portable.exe**](%s) | Windows 10 / 11 | **Portable EXE** - a single file, no installer, works offline, runs from a USB stick. |
| [**Open in browser (PWA)**](%s) | Any device | Open the live web app, then use *Install app* / *Add to Home screen*. Works offline after the first visit. |
| [SHA256SUMS.txt](%s) | All | SHA-256 checksums to verify your download. |

**Which one should I pick?**

- **Live APK** is the best daily driver. After the first launch with internet, its service worker caches the app so it keeps working offline, and every new version arrives automatically on the next launch. Open *Data & Settings* and tap *Download Everything for Offline Use* to keep all 3,627 page scans on the phone as well (about 390 MB).
- **Offline APK** is a frozen copy for archives and for phones that will never see the internet. To update it, install the newer offline APK over the old one.
- Both APKs are signed with the same permanent release key, so each one installs over its own older versions without uninstalling and without losing data. The Live APK is a **separate Android app** (package `.live`): its data is not shared with the Offline APK, so use *Backup / Restore* in the app to move your notes and bookmarks between them.
- If an update is not visible yet, GitHub Pages may need about 10 minutes - fully close and reopen the app once.
- If an Android installer (for example Infinix XOS) hangs on *Installing...*, temporarily turn **Play Protect off** while installing.
- Windows SmartScreen may warn about the unsigned EXE: click *More info*, then *Run anyway*.
%s""" % (START, STAMP, OFFLINE_LABEL, OFFLINE, APP, LIVE, APP, EXE, PAGES, SUMS, END)


def urdu():
    return """%s
## 📥 ایپ ڈاؤن لوڈ کریں

%s

| ڈاؤن لوڈ | پلیٹ فارم | تفصیل |
|---|---|---|
| [**%s**](%s) | اینڈرائیڈ | **آف لائن APK** - پوری ایپ اور تمام 19 کتابیں فائل کے اندر ہیں۔ انٹرنیٹ کے بغیر ہمیشہ چلتی ہے۔ نیا ورژن اسی کے اوپر انسٹال کریں، آپ کا ڈیٹا محفوظ رہتا ہے۔ |
| [**%s-live.apk**](%s) | اینڈرائیڈ | **لائیو APK** - ایک بار انسٹال کریں اور بھول جائیں۔ صرف پہلی بار انٹرنیٹ چاہیے، پھر خود اپ ڈیٹ ہوتی رہتی ہے۔ **روزانہ استعمال کے لیے بہترین۔** |
| [**%s-portable.exe**](%s) | ونڈوز 10 / 11 | **پورٹیبل EXE** - صرف ایک فائل، انسٹال کی ضرورت نہیں، انٹرنیٹ کے بغیر چلتی ہے، USB سے بھی چلتی ہے۔ |
| [**براؤزر میں کھولیں (PWA)**](%s) | ہر ڈیوائس | ویب ایپ کھول کر *Install app* یا *Add to Home screen* دبائیں۔ پہلی وزٹ کے بعد انٹرنیٹ کے بغیر بھی چلتی ہے۔ |

- لائیو APK میں *سیٹنگز* کھول کر *Download Everything for Offline Use* دبائیں تو تمام 3,627 صفحات بھی موبائل میں محفوظ ہو جاتے ہیں (تقریباً 390 MB)۔
- لائیو APK ایک الگ اینڈرائیڈ ایپ ہے، اس کا ڈیٹا آف لائن APK سے الگ ہوتا ہے۔ نوٹس اور بک مارکس منتقل کرنے کے لیے ایپ کا *Backup / Restore* استعمال کریں۔
- اگر انسٹال کے دوران "Installing..." پر رک جائے تو انسٹال کے وقت کچھ دیر کے لیے Play Protect بند کر دیں۔
%s""" % (START, STAMP, OFFLINE_LABEL, OFFLINE, APP, LIVE, APP, EXE, PAGES, END)


def patch(path, block, anchor_regex, before=False):
    if not os.path.exists(path):
        return
    with open(path, "r", encoding="utf-8", newline="") as handle:
        text = handle.read()
    nl = "\r\n" if "\r\n" in text else "\n"
    body = block.replace("\n", nl)
    pattern = re.compile(re.escape(START) + r".*?" + re.escape(END), re.S)
    if pattern.search(text):
        new = pattern.sub(lambda m: body, text, count=1)
    else:
        m = re.search(anchor_regex, text, re.M | re.S)
        if not m:
            return
        if before:
            new = text[:m.start()] + body + nl + nl + "---" + nl + nl + text[m.start():]
        else:
            new = text[:m.end()] + nl + nl + body + nl + text[m.end():]
    if new != text:
        with open(path, "w", encoding="utf-8", newline="") as handle:
            handle.write(new)
        print("updated", path)


if __name__ == "__main__":
    patch("README.md", english(), r"^<div align=\"center\">.*?^</div>$")
    patch("CLIENT-README.md", urdu(), r"^## 📑 فہرستِ مضامین$", before=True)
