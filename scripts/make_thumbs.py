"""Make small list thumbnails for post covers: static/images/x.png -> static/thumbs/images/x.webp
Run after adding posts: python3 scripts/make_thumbs.py  (needs Pillow). Lists use the full image until then."""
import glob, os, re
from PIL import Image, ImageOps
made = 0
for f in glob.glob("content/posts/**/*.md", recursive=True):
    fm = open(f, encoding="utf-8").read().split("---")[1]
    m = re.search(r"^\s+image:\s*[\"']?(/[^\"'\n]+)", fm, re.M)
    if not m: continue
    rel = m[1].strip(); src = "static" + rel; out = "static/thumbs" + os.path.splitext(rel)[0] + ".webp"
    if not os.path.isfile(src) or (os.path.isfile(out) and os.path.getmtime(out) >= os.path.getmtime(src)): continue
    im = ImageOps.exif_transpose(Image.open(src))
    if im.width <= 700 and os.path.getsize(src) < 45000: continue
    im = im.convert("RGBA") if im.mode in ("P", "LA", "RGBA") else im.convert("RGB")
    if im.mode == "RGBA":
        bg = Image.new("RGB", im.size, "white"); bg.paste(im, mask=im.split()[3]); im = bg
    im.thumbnail((760, 1200), Image.LANCZOS)
    os.makedirs(os.path.dirname(out), exist_ok=True); im.save(out, "WEBP", quality=74, method=6); made += 1
print("thumbnails made:", made)
