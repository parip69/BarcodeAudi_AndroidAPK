"""Deterministic exports from the user's original; requires Pillow (no image generation)."""
from pathlib import Path
from PIL import Image, ImageDraw
import shutil
ROOT = Path(__file__).resolve().parents[2]
SOURCE = Path(__file__).with_name('lgi-original.png')
# Remove only the original's outer black padding; retain the complete silver frame.
logo = Image.open(SOURCE).convert('RGB').crop((100, 100, 1436, 1436))
def render(size, scale=1):
    w,h = size if isinstance(size,tuple) else (size,size)
    out=Image.new('RGB',(w,h),'black')
    im=logo.copy(); im.thumbnail((round(w*scale),round(h*scale)),Image.Resampling.LANCZOS)
    out.paste(im,((w-im.width)//2,(h-im.height)//2)); return out
def save(path,size,scale=1):
    p=ROOT/path;p.parent.mkdir(parents=True,exist_ok=True);render(size,scale).save(p)
assets='app/src/main/assets/icons/'
for name,size,scale in [('icon-192.png',192,1),('icon-512.png',512,1),('apple-touch-icon.png',180,1),('icon-maskable-192.png',192,1),('icon-maskable-512.png',512,1)]:
    save(assets+name,size,scale)
save('Privat/IconDesign/lgi-barcode-logo.png',1254,1)
for density,size in [('mdpi',48),('hdpi',72),('xhdpi',96),('xxhdpi',144),('xxxhdpi',192)]:
    for suffix,scale in [('',1),('_round',1)]:
        save(f'app/src/main/res/mipmap-{density}/ic_launcher{suffix}.png',size,scale)
# 108 dp canvas: 72 dp artwork fills the launcher viewport like the previous icon.
# Android masks the decorative outer corners; barcode and letters stay central.
for density,factor in [('mdpi',1),('hdpi',1.5),('xhdpi',2),('xxhdpi',3),('xxxhdpi',4)]:
    save(f'app/src/main/res/drawable-{density}/ic_launcher_foreground.png',round(108*factor),72/108)
p=ROOT/'app/src/main/res/drawable/ic_launcher_foreground.png'
if p.exists(): p.unlink()
# Keep card copy and frame; replace the entire old logo area, including its shadow.
for name in ['share-card.png','share-card-lgi-v2.png','share-card-preview.jpg','share-card-preview-lgi-v2.jpg']:
    p=ROOT/assets/name
    if not p.exists(): continue
    card=Image.open(p).convert('RGB');w,h=card.size
    box=tuple(round(v*w/1200) for v in (110,120,490,490))
    card.paste(render((box[2]-box[0],box[3]-box[1])),box[:2]);card.save(p,quality=85,optimize=True) if p.suffix == '.jpg' else card.save(p)
shutil.copyfile(SOURCE,ROOT/'Privat/IconDesign/barcode-gloss-master.png')
preview=Image.new('RGB',(760,430),'#232327')
for x,scale in [(55,1),(435,1)]:
    im=render(270,scale)
    if x==435:
        mask=Image.new('L',(270,270));ImageDraw.Draw(mask).ellipse((0,0,269,269),fill=255)
        preview.paste(im,(x,40),mask)
    else: preview.paste(im,(x,40))
ImageDraw.Draw(preview).text((55,340),'Original / Legacy',fill='white')
ImageDraw.Draw(preview).text((435,340),'Round safe area',fill='white')
preview.save(SOURCE.with_name('icon-vorschau.png'))
