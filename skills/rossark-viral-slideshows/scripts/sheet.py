"""Numbered contact sheet of every image in the given folders. Prints index -> file.
Usage: sheet.py out.jpg images/<search> [more folders]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw
files = sorted(f for d in sys.argv[2:] for f in Path(d).iterdir() if f.suffix.lower() in ('.jpg','.png','.webp','.jpeg'))
cols, cell = 8, 220
rows = (len(files)+cols-1)//cols
sheet = Image.new('RGB', (cols*cell, rows*(cell+20)), 'white')
d = ImageDraw.Draw(sheet)
for i, f in enumerate(files):
    im = Image.open(f).convert('RGB'); im.thumbnail((cell-6, cell-6))
    x, y = (i%cols)*cell, (i//cols)*(cell+20)
    sheet.paste(im, (x+3, y+3)); d.text((x+4, y+cell), f"{i}", fill='red')
    print(i, f)
sheet.save(sys.argv[1], quality=85)
