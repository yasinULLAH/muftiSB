import io
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor, as_completed

from PIL import Image

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MAX_EDGE = 1280
QUALITY = 70
COVER_QUALITY = 78


def compress_one(path):
    try:
        before = os.path.getsize(path)
        with Image.open(path) as im:
            im.load()
            if im.mode not in ("RGB", "RGBA"):
                im = im.convert("RGB")
            w, h = im.size
            long_edge = max(w, h)
            is_cover = os.path.basename(path).lower() == "cover.webp"
            max_edge = 700 if is_cover else MAX_EDGE
            if long_edge > max_edge:
                scale = max_edge / float(long_edge)
                im = im.resize((max(1, round(w * scale)), max(1, round(h * scale))), Image.Resampling.LANCZOS)
                w, h = im.size
            quality = COVER_QUALITY if is_cover else QUALITY
            buf = io.BytesIO()
            im.save(buf, "WEBP", quality=quality, method=6, smart_subsampling=True, use_sharp_yuv=True)
            data = buf.getvalue()
            if len(data) >= before:
                with Image.open(path) as orig:
                    w, h = orig.size
                return (path, before, before, w, h, False)
            tmp = path + ".tmp"
            with open(tmp, "wb") as fh:
                fh.write(data)
            os.replace(tmp, path)
            return (path, before, len(data), w, h, True)
    except Exception as exc:
        return (path, -1, -1, 0, 0, False, str(exc))


def main():
    root = os.path.abspath(sys.argv[1]) if len(sys.argv) > 1 else ROOT
    files = []
    for base in ("maktaba/books",):
        bdir = os.path.join(root, base)
        for slug in sorted(os.listdir(bdir)):
            book = os.path.join(bdir, slug)
            cover = os.path.join(book, "cover.webp")
            if os.path.isfile(cover):
                files.append(cover)
            pages = os.path.join(book, "pages")
            if os.path.isdir(pages):
                for name in sorted(os.listdir(pages)):
                    if name.lower().endswith(".webp"):
                        files.append(os.path.join(pages, name))
    print("Compressing %d WebP files..." % len(files), flush=True)
    total_before = 0
    total_after = 0
    done = 0
    started = time.time()
    workers = min(12, max(2, (os.cpu_count() or 4)))
    failures = 0
    with ProcessPoolExecutor(max_workers=workers) as pool:
        futs = [pool.submit(compress_one, f) for f in files]
        for fut in as_completed(futs):
            res = fut.result()
            done += 1
            if len(res) == 7:
                failures += 1
                print("FAILED", res[0], res[6], flush=True)
                continue
            path, before, after, w, h, changed = res
            total_before += before
            total_after += after
            if done % 100 == 0 or done == len(files):
                elapsed = time.time() - started
                print("%d/%d  %.1f MB -> %.1f MB (%.1f%%)  %.0fs" % (
                    done, len(files), total_before / 1048576, total_after / 1048576,
                    (1 - total_after / max(1, total_before)) * 100, elapsed), flush=True)
    print("DONE: %.2f MB -> %.2f MB (saved %.1f%%, failures=%d)" % (
        total_before / 1048576, total_after / 1048576,
        (1 - total_after / max(1, total_before)) * 100, failures), flush=True)


if __name__ == "__main__":
    main()
