#!/usr/bin/env python3
"""Programmsymbol von Wuerfelglueck: ein weisser und ein roter Wuerfel.
Benutzt die Zeichenfunktionen aus make_sprites.py.

Erzeugt Wuerfelglueck/wgicon.goh (64x40, 48x30, 32x20, 15x15 - 4 Bit mit Maske),
icon/wuerfelglueck-64x40.pcx zum Nachbearbeiten im Icon-Editor und
icon/vorschau.png.   Aufruf: python3 tools/make_icon.py
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
import math
from PIL import Image
import numpy as np
import make_sprites as m

def die(c, x, y, s, deg, top, col, pip):
    """Wuerfel mit Kante s, um deg gedreht: Vorderseite, Oberseite, rechte Seite; x, y = Mitte vorn"""
    a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    r = lambda u,v: (x+u*ca-v*sa, y+u*sa+v*ca)
    h = s/2; d = s*.34; f = lambda pts: [w for p in pts for w in r(*p)]
    front = f([(-h,-h),(h,-h),(h,h),(-h,h)]); up = f([(-h,-h),(-h+d,-h-d),(h+d,-h-d),(h,-h)]); side = f([(h,-h),(h+d,-h-d),(h+d,h-d),(h,h)])
    for q in (front,up,side): c.poly(q,col[1],m.BLACK,1)
    c.poly(up,col[0]); c.poly(side,col[2]); c.poly(front,col[1])
    q = h*.52
    for k,(u,v) in enumerate(((-q,-q),(0,-q),(q,-q),(-q,0),(0,0),(q,0),(-q,q),(0,q),(q,q))):
        if {5:0x155,6:0x16d,3:0x111,1:0x10}[top]>>k & 1: c.ell(*r(u,v),s*.105,s*.105,pip)

def icon(w, h):
    white = (m.WHITE,m.WHITE,m.LGREY); red = (m.RED,m.RED,m.DRED)
    if w == 15:                                 # Werkzeug: nur ein Wuerfel
        m.Z = 1; c = m.C(15,15); c.rnd(1.2,1.2,13.8,13.8,2,m.WHITE,m.BLACK,1)
        for x,y in ((4,4),(11,4),(7.5,7.5),(4,11),(11,11)): c.ell(x,y,1.2,1.2,m.BLACK)
        return c.small16()
    m.Z = h/40; c = m.C(64,40)
    die(c,45,16,18,14,6,red,m.WHITE); die(c,17,24,21,-12,5,white,m.BLACK)
    return c.small16(1.1)

def raw(p):
    """unkomprimiertes 4-Bit-Bitmap mit Maske, je Zeile Maske und Punkte"""
    out = []; h, w = p.shape
    for r in p:
        out += [int(''.join('1' if v >= 0 else '0' for v in r[x:x+8]).ljust(8,'0'),2) for x in range(0,w,8)]
        v = [max(int(q),0) for q in r]+[0]*(w&1); out += [v[i]<<4|v[i+1] for i in range(0,len(v),2)]
    return out

root = Path(__file__).resolve().parent.parent
out = ['/* Erzeugt von tools/make_icon.py - Wuerfelglueck-Symbol (zwei Wuerfel) */\n\n']; pics = []
for name,size,style,w,h in (('WGLargeIconMoniker','large','icon',64,40),('WGSmallIconMoniker','standard','icon',48,30),
                            ('WGTinyIconMoniker','tiny','icon',32,20),('WGMiniIconMoniker','tiny','tool',15,15)):
    p = icon(w,h); assert p.shape == (h,w), p.shape; pics.append(p); d = raw(p)
    out.append('@visMoniker %s = {\n    size = %s;\n    style = %s;\n    aspectRatio = normal;\n    color = color4;\n'
               '    cachedSize = %d, %d;\n    gstring {\n\tGSDrawBitmapAtCP(%d),\n\tBitmap(%d, %d, BMC_UNCOMPACTED, (BMF_4BIT | BMT_MASK)),\n'
               '%s,\n\tGSEndString()\n    }\n}\n\n'%(name,size,style,w,h,len(d)+6,w,h,
               ',\n'.join('\t\t'+', '.join('0x%02x'%v for v in d[i:i+16]) for i in range(0,len(d),16))))
(root/'Wuerfelglueck/wgicon.goh').write_text(''.join(out), newline='\n')
im = Image.fromarray(np.where(pics[0] < 0, 15, pics[0]).astype(np.uint8), 'P'); im.putpalette(sum(map(list,m.EGA),[])+[0]*720)
im.save(root/'icon/wuerfelglueck-64x40.pcx')
sheet = Image.new('RGB',(840,176),(170,170,170)); x = 8
for p in pics:
    a = np.array(m.EGA,np.uint8)[np.maximum(p,0)]; a[p < 0] = 170
    i = Image.fromarray(a).resize((p.shape[1]*4,p.shape[0]*4),0); sheet.paste(i,(x,8)); x += i.width+20
sheet.crop((0,0,x,176)).save(root/'icon/vorschau.png')
