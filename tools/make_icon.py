#!/usr/bin/env python3
"""Programmsymbol: ein Puzzleteil mit Sonne, Kirche und zwei Kindern.
Erzeugt Wimmelbildpuzzle/wbicon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit
Maske), icon/wimmelbildpuzzle-64x40.pcx zum Nachbearbeiten im Icon-Editor
und icon/vorschau.png.   Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import subprocess, struct
from pathlib import Path
import numpy as np
from PIL import Image
from bilder import *
EGA = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),(170,170,170),(85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),(255,85,255),(255,255,85),(255,255,255)]
root = Path(__file__).resolve().parent.parent; S = 1.0

def teil(klein):
    """Puzzleteil 64 x 40, Grund magenta; klein: nur das Teil mit einem Gesicht"""
    f = Fig(); f.out = 0; k = Pt
    g = box(8, 8, 50, 39) if not klein else box(2, 12, 48, 58)
    if klein: g = g.union(k(25, 7).buffer(8)).union(k(53, 35).buffer(8)).union(box(21,8,29,14)).union(box(46,31,54,39)); g = g.difference(k(6, 35).buffer(7))
    else: g = g.union(k(55, 23).buffer(6)).union(k(29, 5).buffer(4.6)).union(box(26,4,32,10)).difference(k(10, 23).buffer(5.4))
    f.geo('#000000', g.buffer(1.3), o=False); inn = g.buffer(-.2)
    boden = 40 if klein else 28
    f.geo('#5599ff', inn, o=False); f.geo('#00aa00', inn.intersection(box(0, boden, 64, 64)), o=False)
    F = lambda n, x, y, s, c: f.add((lambda q: (setattr(q, 'sh', [((c[a-1] if a < 8 else c[a-9]) if isinstance(a, int) and a < 16 else a, d) for a, d in q.sh]), q)[1])(n), x, y, s)
    C = ['#ffcc99','#663300','#ff5555','#0000aa','#ffff55','#000000']
    if klein: f.ell('#ffff55', 25, 34, 15, o=False); [f.ell('#000000', x, 30, 2.4, o=False) for x in (19,31)]; f.line('#aa0000', 3, (16,38),(21,43),(29,43),(34,38), o=False); return f
    f.ell('#ffff55', 44, 13, 4.4, o=False)
    F(D['kirche'](), 25, 30, .135, [None,None,'#ffffff','#aa0000','#ffff55','#663300'][:2]+['#ffffff','#aa0000','#ffff55','#663300'])
    F(mensch('winkt','hose','kurz',None,None,1), 38, 37, .42, C); F(mensch('jubelt','kleid','zopf',None,None,1), 21, 38, .42, [C[0],'#aa5500','#ffff55',C[3],C[4],C[5]])
    return f

def malen(f, w, h, W0, H0, z=16):
    """gross rendern (shapely -> Pillow), dann auf w x h verkleinern"""
    from PIL import ImageDraw
    m = z; im = Image.new('RGB', (w*m, h*m), (255, 0, 255)); d = ImageDraw.Draw(im); sx, sy = w*m/W0, h*m/H0
    for c, q in f.sh:
        if c is None: continue
        c = tuple(int(c[i:i+2], 16) for i in (1,3,5))
        if isinstance(q, tuple): d.ellipse([(q[0]-q[2])*sx, (q[1]-q[3])*sy, (q[0]+q[2])*sx, (q[1]+q[3])*sy], fill=c)
        else: d.polygon([(x*sx, y*sy) for x, y in q[0]], fill=c)
    a = np.asarray(im).reshape(h, m, w, m, 3).astype(int); out = np.zeros((h, w), int)
    for y in range(h):
        for x in range(w):
            p = a[y, :, x].reshape(-1, 3); mg = (p == (255,0,255)).all(1)
            if mg.mean() > .5: out[y, x] = -1; continue
            v = p[~mg].mean(0); out[y, x] = min(range(16), key=lambda i: sum((v[j]-EGA[i][j])**2*(3,5,2)[j] for j in range(3)))
    return out
def raw(p):
    out = []; h, w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8,'0'),2) for x in range(0,w,8)]
        v = [max(int(q),0) for q in r]+[0]*(w&1); out += [v[i]<<4|v[i+1] for i in range(0,len(v),2)]
    return out
out = ['/* Erzeugt von tools/make_icon.py - Programmsymbol (Puzzleteil) */\n\n']; pics = []
for name,size,style,w,h in (('WBLargeIconMoniker','large','icon',64,40),('WBSmallIconMoniker','standard','icon',48,30),('WBTinyIconMoniker','tiny','icon',32,20),('WBMiniIconMoniker','tiny','tool',15,15)):
    p = malen(teil(w == 15), w, h, 64, 64 if w == 15 else 40); pics.append(p); d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n%s,\n\tGSEndString()\n    }\n}\n\n'%(name,size,style,w,h,len(d)+6,w,h,',\n'.join('\t\t'+', '.join('0x%02x'%v for v in d[i:i+16]) for i in range(0,len(d),16))))
(root/'Wimmelbildpuzzle/wbicon.goh').write_text(''.join(out), newline='\n'); (root/'icon').mkdir(exist_ok=True)
im = Image.fromarray(np.where(pics[0] < 0, 15, pics[0]).astype(np.uint8), 'P'); im.putpalette(sum(map(list,EGA),[])+[0]*720); im.save(root/'icon/wimmelbildpuzzle-64x40.pcx')
sheet = Image.new('RGB',(840,176),(170,170,170)); x = 8
for p in pics:
    a = np.array(EGA,np.uint8)[np.maximum(p,0)]; a[p < 0] = 170; i = Image.fromarray(a).resize((p.shape[1]*4,p.shape[0]*4),0); sheet.paste(i,(x,8)); x += i.width+20
sheet.crop((0,0,x,176)).save(root/'icon/vorschau.png')
