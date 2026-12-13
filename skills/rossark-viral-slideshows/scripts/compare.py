"""Side by side: a reference slide and your render, same height, for matching a format's look.
Usage: compare.py out.jpg reference.jpg slides/<post>/05.jpg [more pairs: ref2.jpg ours2.jpg ...]"""
import sys
from PIL import Image

out, files = sys.argv[1], sys.argv[2:]
if len(files) < 2 or len(files) % 2:
    sys.exit(__doc__)
H, gap = 960, 16
cells = []
for f in files:
    im = Image.open(f).convert("RGB")
    cells.append(im.resize((round(im.width * H / im.height), H), Image.LANCZOS))
rows = [cells[i:i + 2] for i in range(0, len(cells), 2)]
W = max(sum(c.width for c in r) + gap * 3 for r in rows)
sheet = Image.new("RGB", (W, len(rows) * (H + gap) + gap), (110, 110, 110))
for y, r in enumerate(rows):
    x = gap
    for c in r:
        sheet.paste(c, (x, gap + y * (H + gap)))
        x += c.width + gap
sheet.save(out, quality=88)
print(out)
