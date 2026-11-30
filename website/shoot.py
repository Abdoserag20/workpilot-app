#!/usr/bin/env python3
import subprocess, os, sys
from PIL import Image

D = '/downloads/wp-site-design'
OUT = os.path.join(D, 'shots')
os.makedirs(OUT, exist_ok=True)
PAGES = ['index','features','how','gallery','about','faq','reviews','blog','contact','privacy','terms']

def shoot(page, width, tag):
    raw = os.path.join(OUT, f'{tag}-{page}-raw.png')
    url = f'file://{D}/{page}.html'
    subprocess.run(['google-chrome','--headless','--disable-gpu','--no-sandbox','--hide-scrollbars',
                    f'--window-size={width},6000', f'--screenshot={raw}', url],
                   capture_output=True)
    im = Image.open(raw).convert('RGB')
    w,h = im.size
    bg = im.getpixel((2, h-2))
    # find last non-background row
    px = im.load()
    last = 0
    for y in range(h-1, -1, -1):
        row_diff = False
        for x in range(0, w, 24):
            p = px[x,y]
            if abs(p[0]-bg[0])>6 or abs(p[1]-bg[1])>6 or abs(p[2]-bg[2])>6:
                row_diff = True; break
        if row_diff:
            last = y; break
    im.crop((0,0,w,min(h,last+40))).save(os.path.join(OUT, f'{tag}-{page}.png'))
    os.remove(raw)
    print(tag, page, 'cropped to', last+40)

for p in PAGES:
    shoot(p, 1280, 'desktop')
    shoot(p, 390, 'mobile')
print('DONE')
