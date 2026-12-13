"""Grid of slides letterboxed like TikTok. Usage: grid.py out.jpg slides_dir [cols]"""
import sys
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
files = sorted(Path(sys.argv[2]).glob('*.jpg')); cols=int(sys.argv[3]) if len(sys.argv)>3 else 6
cw, ch, g = 300, 534, 8
rows=(len(files)+cols-1)//cols
out = Image.new('RGB', (cols*(cw+g)+g, rows*(ch+g)+g), (110,110,110)); d=ImageDraw.Draw(out)
try: f=ImageFont.truetype('/System/Library/Fonts/SFNS.ttf', 22)
except OSError: f=ImageFont.load_default()
for i,p in enumerate(files):
    cell = Image.new('RGB',(cw,ch),(18,18,18)); im=Image.open(p).convert('RGB'); im.thumbnail((cw,ch), Image.LANCZOS)
    cell.paste(im,((cw-im.width)//2,(ch-im.height)//2))
    x,y = g+(i%cols)*(cw+g), g+(i//cols)*(ch+g); out.paste(cell,(x,y)); d.rectangle((x,y,x+34,y+28),fill='black'); d.text((x+5,y+2),str(i+1),font=f,fill='yellow')
out.save(sys.argv[1], quality=88)
