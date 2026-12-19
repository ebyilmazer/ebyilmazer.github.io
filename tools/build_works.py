"""Reads the works/ folder and writes works.js, the project list the site shows.

Folder rules (see NASIL-KULLANILIR.md):
  works/<NN> <Project name>/   one folder per project, NN = order on the site
    <n>.jpg / .png / .webp      images, n = order in the strip ("8 wireframe.png" is fine)
    <n>.txt                     a YouTube link (a video in the strip at position n)
    info.txt                    line 1: what you did (comma separated)
                                line 2: studio (optional)
                                line 3 (optional): landscape
Run:  python tools/build_works.py      (GitHub runs it for you on every upload)
"""
import hashlib
import json
import os
import re
import sys
from urllib.parse import quote

try:
    from PIL import Image          # GitHub installs this; without it the strip just uses the originals
except ImportError:
    Image = None

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
WORKS = os.path.join(ROOT, "works")
IMAGE = {".jpg", ".jpeg", ".png", ".webp", ".gif"}
YT = re.compile(r"(?:youtu\.be/|youtube\.com/(?:watch\?(?:.*&)?v=|shorts/|embed/|live/))([A-Za-z0-9_-]{11})")


def lead_number(name):
    m = re.match(r"\s*(\d+)", name)
    return int(m.group(1)) if m else None


def url(*parts):
    return "/".join(quote(p) for p in parts)


def version(path):
    """A short fingerprint of the file, so browsers fetch it again whenever it changes."""
    with open(path, "rb") as f:
        return hashlib.sha1(f.read()).hexdigest()[:8]


def web_copy(path, landscape):
    """One high-quality WebP of the image, used both in the strip and in the large view.
    Same picture, about half the weight of a JPG. Only very large images are scaled down."""
    if Image is None or path.lower().endswith(".gif"):
        return None
    try:
        with Image.open(path) as im:
            limit = 2560 if landscape else 1600            # wider than any screen shows it
            name = version(path) + ".webp"
            out = os.path.join(ROOT, "web", name)
            if not os.path.exists(out):
                os.makedirs(os.path.dirname(out), exist_ok=True)
                im = im.convert("RGBA" if im.mode in ("RGBA", "LA", "P") else "RGB")
                if im.width > limit:
                    im = im.resize((limit, round(im.height * limit / im.width)), Image.LANCZOS)
                im.save(out, "WEBP", quality=90, method=6)
            return "web/" + name
    except Exception as e:
        problems.append(f"'{os.path.relpath(path, WORKS)}': WebP kopyası yapılamadı ({e}), orijinali kullanılacak")
        return None


def read_lines(path):
    with open(path, encoding="utf-8-sig") as f:
        return [l.strip() for l in f.read().splitlines()]


problems = []
works = []
def plain(name):
    """The project's name without its leading number, for matching lines of Order.txt: "02 Cake Slices" -> "cake slices"."""
    return re.sub(r"^\s*\d+\s*[-_.]?\s*", "", name).strip().lower()


# works/Order.txt (optional) sets the order on the site, one project name per line, numbers not needed.
# A line starting with "-" hides that project; a line starting with "#" is a note. Projects not listed come after,
# by their folder number. A folder whose name starts with "_" (or ".") is always left off the site.
order, hidden = {}, set()
order_file = next((os.path.join(WORKS, n) for n in (os.listdir(WORKS) if os.path.isdir(WORKS) else []) if n.lower() == "order.txt"), "")   # Order.txt, any letter case
if os.path.isfile(order_file):
    with open(order_file, encoding="utf-8-sig") as f:
        for line in f:
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if line.startswith("-"):
                hidden.add(plain(line[1:]))
            else:
                order.setdefault(plain(line), len(order))

folders = sorted(
    (d for d in os.listdir(WORKS)
     if os.path.isdir(os.path.join(WORKS, d)) and not d.startswith((".", "_")) and plain(d) not in hidden),
    key=lambda d: (plain(d) not in order, order.get(plain(d), 0), lead_number(d) is None, lead_number(d) or 0, d.lower()),
) if os.path.isdir(WORKS) else []
for name in order:
    if not any(plain(d) == name for d in folders):
        problems.append(f"Order.txt: \"{name}\" adında bir proje klasörü yok")

for folder in folders:
    path = os.path.join(WORKS, folder)
    if lead_number(folder) is None and plain(folder) not in order:
        problems.append(f"'{folder}': klasör adı numarayla başlamıyor, en sona kondu")
    title = re.sub(r"^\s*\d+[\s._-]*", "", folder).strip() or folder

    tags, studio, landscape = [], "", False
    info = os.path.join(path, "info.txt")
    if os.path.exists(info):
        lines = [l for l in read_lines(info) if l]
        landscape = any(l.lower() in ("landscape", "yatay") for l in lines)   # may be on any line
        lines = [l for l in lines if l.lower() not in ("landscape", "yatay")]
        if lines:
            tags = [t.strip() for t in lines[0].split(",") if t.strip()]
        if len(lines) > 1:
            studio = lines[1]                                                 # optional: left out, no studio is shown
    else:
        problems.append(f"'{folder}': info.txt yok")

    items, pending_thumbs, posters = [], [], {}
    for name in os.listdir(path):
        stem, ext = os.path.splitext(name)
        ext = ext.lower()
        if name.lower() == "info.txt" or name.startswith("."):
            continue
        n = lead_number(stem)
        if ext in IMAGE and n is not None and any(w in stem.lower() for w in ("poster", "kapak")):
            posters[n] = os.path.join(path, name)        # "2 poster.jpg": the still shown for video 2 before it plays
            continue
        if ext in IMAGE:
            if n is None:
                problems.append(f"'{folder}/{name}': numara yok, atlandı")
                continue
            items.append((n, name, url("works", folder, name) + "?v=" + version(os.path.join(path, name))))
            pending_thumbs.append(len(items) - 1)
        elif ext == ".txt":
            if n is None:
                continue
            text = " ".join(read_lines(os.path.join(path, name)))
            m = YT.search(text)
            if m:
                items.append((n, name, {"yt": m.group(1)}))
            else:
                problems.append(f"'{folder}/{name}': içinde YouTube linki bulunamadı")
        elif ext in (".psd", ".tif", ".tiff", ".exr", ".tga"):
            problems.append(f"'{folder}/{name}': bu format sitede gösterilemez, JPG ya da PNG olarak kaydet")
    for k in pending_thumbs:
        n, name, full = items[k]
        web = web_copy(os.path.join(path, name), landscape)
        if web:
            items[k] = (n, name, web)
    for n, p in posters.items():
        vids = [it for it in items if it[0] == n and isinstance(it[2], dict) and "yt" in it[2]]
        if not vids:
            problems.append(f"'{folder}/{os.path.basename(p)}': {n} numaralı bir video yok, kapak kullanılmadı")
            continue
        web = web_copy(p, landscape)
        vids[0][2]["poster"] = web or (url("works", folder, os.path.basename(p)) + "?v=" + version(p))
    items.sort(key=lambda x: (x[0], x[1].lower()))
    if not items:
        problems.append(f"'{folder}': içinde görsel ya da video yok, atlandı")
        continue
    work = {"title": title, "tags": tags, "studio": studio, "media": [i[2] for i in items]}
    if landscape:
        work["landscape"] = True
    works.append(work)

with open(os.path.join(ROOT, "works.js"), "w", encoding="utf-8") as f:
    f.write("// Generated by tools/build_works.py from the works/ folder. Do not edit by hand.\n")
    f.write("window.WORKS = " + json.dumps(works, ensure_ascii=False, indent=2) + ";\n")

# Point index.html at this exact works.js, so an old copy in the browser's cache is not used.
index = os.path.join(ROOT, "index.html")
with open(index, encoding="utf-8") as f:
    page = f.read()
page = re.sub(r'src="works\.js(\?v=[0-9a-f]+)?"', 'src="works.js?v=' + version(os.path.join(ROOT, "works.js")) + '"', page)
with open(index, "w", encoding="utf-8") as f:
    f.write(page)

print(f"{len(works)} proje yazıldı.")
for p in problems:
    print("UYARI:", p)
sys.exit(0)
