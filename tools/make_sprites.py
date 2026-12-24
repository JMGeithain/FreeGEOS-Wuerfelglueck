#!/usr/bin/env python3
"""Zeichnet die Bilder von Wuerfelglueck (Wuerfelbecher, Krone) und schreibt
Wuerfelglueck/wgsprite.goh sowie die Liste der Bloecke in wuerfel.gp.
Die Wuerfel selbst sind keine Bilder, siehe wgwuerf.goh.

Jedes Bild gibt es 1fach, 1,5fach und 2fach und in zwei Saetzen:
  A  GEOS-Farbpalette mit 256 Farben, gerastert
  B  die 16 Standardfarben (fuer VGA)

Aufruf: python3 tools/make_sprites.py      (braucht numpy und pillow)
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from pathlib import Path
import math
import numpy as np
from PIL import Image, ImageDraw

EGA = [(0,0,0),(0,0,170),(0,170,0),(0,170,170),(170,0,0),(170,0,170),(170,85,0),(170,170,170),
       (85,85,85),(85,85,255),(85,255,85),(85,255,255),(255,85,85),(255,85,255),(255,255,85),(255,255,255)]
# Zeichenfarben: Name, Farbe im 16er-Satz (GEOS-Index), Farbe im RGB-Satz
COLORS = [('T',None,None), ('BLACK',0,(30,16,10)), ('WHITE',15,(255,255,255)), ('YELLOW',14,(255,214,70)),
    ('AMBER',6,(214,140,30)), ('RED',12,(230,50,50)), ('DRED',4,(160,20,30)), ('GREEN',2,(40,146,62)),
    ('BLUE',9,(60,100,230)), ('LGREY',7,(200,200,200)), ('DGREY',8,(110,110,110)), ('INNER',0,(62,26,10)), ('INNER2',4,(110,50,22)),
    ('SEAM',14,(240,190,110))]
NL = 24                                   # Brauntoene des Leders
for k in range(NL): t = k/(NL-1); COLORS.append(('L%d'%k, 0 if t < .1 else 6, (74+150*t, 30+82*t, 10+42*t)))
for k in range(NL): t = k/(NL-1); COLORS.append(('G%d'%k, 6 if t < .45 else 14, (150+105*t, 90+130*t, 10+90*t)))
for i, (n, _, _) in enumerate(COLORS): globals()[n] = i
IDX = np.array([0 if c[1] is None else c[1] for c in COLORS])
RGB = np.array([(0, 0, 0) if c[2] is None else c[2] for c in COLORS], float)
OS = 8                                    # so viele Teilpunkte je Bildpunkt
Z = 1.0                                   # Groesse, setzt main()

class C:
    """Zeichenflaeche; alle Masse in Bildpunkten der 1fachen Groesse"""
    def __init__(s, w, h):
        s.w, s.h = math.ceil(w*Z), math.ceil(h*Z); s.F = OS*Z
        s.im = Image.new('L', (s.w*OS, s.h*OS), T); s.d = ImageDraw.Draw(s.im)
    def b(s, b): x0,y0,x1,y1 = [v*s.F for v in b]; return [x0,y0,max(x0,x1-1),max(y0,y1-1)]
    def rect(s, x0,y0,x1,y1,c): s.d.rectangle(s.b((x0,y0,x1,y1)), fill=c)
    def ell(s, x,y,rx,ry,c,o=None,w=1.1):
        if o is not None: s.d.ellipse(s.b((x-rx-w,y-ry-w,x+rx+w,y+ry+w)), fill=o)
        s.d.ellipse(s.b((x-rx,y-ry,x+rx,y+ry)), fill=c)
    def rnd(s, x0,y0,x1,y1,r,c,o=None,w=1.1):
        if o is not None: s.d.rounded_rectangle(s.b((x0-w,y0-w,x1+w,y1+w)), (r+w)*s.F, fill=o)
        s.d.rounded_rectangle(s.b((x0,y0,x1,y1)), r*s.F, fill=c)
    def poly(s, pts, c, o=None, w=1.1):
        if o is not None:
            q = pts + pts[:2]
            for i in range(0, len(pts), 2): s.line(q[i:i+4], 2*w, o)
        s.d.polygon([v*s.F for v in pts], fill=c)
    def line(s, pts, w, c):
        s.d.line([v*s.F for v in pts], fill=c, width=max(1, round(w*s.F)))
        for i in range(0, len(pts), 2): s.ell(pts[i], pts[i+1], w/2, w/2, c)
    def arc(s, x,y,rx,ry,a0,a1,w,c):
        p = []
        for i in range(17):
            a = math.radians(a0+(a1-a0)*i/16); p += [x+rx*math.cos(a), y+ry*math.sin(a)]
        s.line(p, w, c)

    def small16(s, bias=1.3):
        """16 Farben: je Punkt gewinnt die haeufigste Farbe. -1 = durchsichtig"""
        a = np.asarray(s.im); k = np.where(a == T, 16, IDX[a]).reshape(s.h,OS,s.w,OS).transpose(0,2,1,3).reshape(s.h,s.w,OS*OS)
        n = np.stack([(k==c).sum(2) for c in range(17)],2).astype(float); n[:,:,0] *= bias
        k = n.argmax(2); return np.where(k == 16, -1, k)
    def small_rgb(s):
        """RGB: Mittelwert der Farben"""
        a = np.asarray(s.im); op = (a != T).astype(float)
        sh = lambda v: v.reshape(s.h,OS,s.w,OS,-1).sum((1,3))
        n = sh(op); return sh(RGB[a]*op[...,None])/np.maximum(n,1), n[...,0] >= OS*OS/2

# ------------------------------------------------------------------ Bilder
def cup(deg):
    """Lederbecher, um deg Grad nach rechts gekippt, Mitte bei 46, 48"""
    c = C(92,96); a = math.radians(deg); ca, sa = math.cos(a), math.sin(a)
    def r(p): return [v for x,y in p for v in (46+x*ca-y*sa, 48+x*sa+y*ca)]
    def oval(y, rx, ry, a0=0, a1=360, n=40): return [(rx*math.cos(math.radians(a0+(a1-a0)*i/n)), y+ry*math.sin(math.radians(a0+(a1-a0)*i/n))) for i in range(n+1)]
    top, bot, w0, w1 = -27, 27, 27, 21
    def wid(y): return w0+(w1-w0)*(y-top)/(bot-top)
    def band(y0, y1, extra, ramp):
        """Ring um den Becher in schmalen Streifen, vom Licht links nach rechts dunkler"""
        n = 44
        for i in range(n):
            u0, u1 = -math.pi/2+math.pi*i/n, -math.pi/2+math.pi*(i+1.3)/n; u = math.sin((u0+u1)/2)
            lum = max(0, min(1, .92-abs(u+.38)**1.5*.72)); p = []
            for y,u_ in ((y0,u0),(y0,u1),(y1,u1),(y1,u0)):
                w = wid(y)+extra; u2 = min(u_, math.pi/2); p.append((w*math.sin(u2), y+w*.3*math.cos(u2)))
            c.d.polygon([v*c.F for v in r(p)], fill=ramp+int(lum*(NL-1)))
    rim = oval(top,w0+1.6,(w0+1.6)*.3)
    # Umriss
    out = oval(top-1,w0+3,(w0+3)*.3+.6,180,360)+oval(bot,w1+2.4,(w1+2.4)*.3+.8,0,180)
    c.poly(r(out),BLACK)
    band(top,bot,0,L0); band(top+7,top+11,.5,G0); band(bot-7,bot-3,.5,G0)
    for i in range(1,15):                   # Naht
        u = -math.pi/2+math.pi*i/15; w = wid(top+15)+.2; q = lambda d: (w*math.sin(u+d), top+15+w*.3*math.cos(u+d))
        c.line(r([q(-.05),q(.05)]),1,SEAM)
    # fuenf Augen als Zierde
    for x,y in ((-7,-2),(7,-2),(0,4),(-7,10),(7,10)):
        yy = y+3; w = wid(yy); u = math.asin(x/w); px, py = r([(x, yy+w*.3*math.cos(u)-1)]); c.ell(px,py,2.2,2.2,YELLOW,G0,.6)
    # Rand und Oeffnung
    c.poly(r(rim),G0+NL-3); c.poly(r(oval(top,w0-1.6,(w0-1.6)*.3)),BLACK); c.poly(r(oval(top+1,w0-2.6,(w0-2.6)*.3-.4)),INNER)
    c.poly(r(oval(top+1,w0-2.6,(w0-2.6)*.3-.4,20,160)),INNER2)
    return c

def crown():
    c = C(30,22)
    c.poly([3,18,1.6,6,8.6,11,15,2,21.4,11,28.4,6,27,18],G0+17,BLACK,1); c.rnd(3,16,27,20,1.2,G0+21,BLACK,1)
    for x,y in ((2.4,5),(15,2.4),(27.6,5)): c.ell(x,y,1.7,1.7,YELLOW,BLACK,.7)
    for x,k in ((8,RED),(15,BLUE),(22,RED)): c.ell(x,18,1.4,1.4,k)
    return c

def sprites():
    S = {}
    # 0 steht, 1 und 2 beim Schuetteln, 3 und 4 beim Ausschuetten
    for i,d in enumerate((0,-15,15,55,98)): S['CUP%d'%i] = cup(d)
    S['CROWN'] = crown(); return S

# ------------------------------------------------------------ Lauflaengen
# 8 Bit: Indizes 16..31 Grautoene, 40..255 der Farbwuerfel 6 x 6 x 6.
BAYER = np.array([[0,8,2,10],[12,4,14,6],[3,11,1,9],[15,7,13,5]])
def to8(rgb):
    """gerastert auf den Farbwuerfel"""
    h, w = rgb.shape[:2]; b = np.tile(BAYER,(h//4+1,w//4+1))[:h,:w,None]/16
    q = np.clip(np.floor(rgb/51+b*.8+.1),0,5).astype(int); n = 40+36*q[...,0]+6*q[...,1]+q[...,2]
    return np.where(n == 255, 31, n)

def row_code(r):
    """eine Zeile: 1..63 = so viele Punkte frei, 64..127 = n-63 mal die
    folgende Farbe, 128..255 = n-127 einzelne Farben folgen, 0 = Ende"""
    r = [int(v) for v in r]; out, i, n = [], 0, len(r)
    while n and r[n-1] < 0: n -= 1
    def run(i):
        j = i
        while j < n and r[j] == r[i]: j += 1
        return j-i
    while i < n:
        k = run(i)
        if r[i] < 0: k = min(k,63); out.append(k); i += k; continue
        if k >= 3: k = min(k,64); out += [63+k, r[i]]; i += k; continue
        j = i
        while j < n and j-i < 128 and r[j] >= 0 and run(j) < 3: j += 1
        out += [127+j-i]+r[i:j]; i = j
    return out+[0]

def packed(pix):
    """pix: Farbnummern, -1 = durchsichtig -> Tabelle der Zeilenanfaenge
    (je 2 Byte, ab Chunkanfang), dann die Zeilen"""
    assert pix.max() < 255; h = pix.shape[0]; tab, dat = [], []
    for r in pix: o = 2*h+len(dat); tab += [o&255,o>>8]; dat += row_code(r)
    return tab+dat

HEAD = """/***********************************************************************
 *
 *  PROJEKT:   Wuerfelglueck 1.0 fuer FreeGEOS
 *  DATEI:     wgsprite.goh  -  alle Bilder
 *
 *  ERZEUGT von tools/make_sprites.py - nicht von Hand aendern.
 *
 *  Jeder Chunk beginnt mit der Lage seiner Zeilen (je ein Wort), dann
 *  folgen die Zeilen als Lauflaengen; Aufbau siehe DrawRuns in wgmal.goh.
 *  Der Name sagt, zu welchem Satz ein Bild gehoert:
 *  A = 256 und mehr Farben, B = 16 Farben; 2, 3, 4 = Groesse 1fach,
 *  1,5fach, 2fach (wie die Variable sz im Programm).
 *
 ***********************************************************************/

"""
def main():
    global Z
    root = Path(__file__).resolve().parent.parent
    sets = {}
    for z in (2,3,4): Z = z/2; sets[z] = sprites()
    names = list(sets[2])
    out = [HEAD, '/* Nummern der Bilder (Index in sprTab und sprSize) */\n']
    out += ['#define SP_%-8s %d\n'%(n,i) for i,n in enumerate(names)]
    out.append('#define SP_NUM      %d\n\n'%len(names))
    res = []; prev = {}
    for tag, bits in (('A',8),('B',4)):
        for z in (2,3,4):
            blk, size, body = 0, 0, []
            def flush():
                nonlocal blk, size, body
                if not body: return
                nm = 'Spr%s%d%d'%(tag,z,blk); res.append(nm)
                out.append('@start %s, data;\n\n'%nm+''.join(body)+'@end %s;\n\n'%nm); blk += 1; size = 0; body = []
            for n in names:
                c = sets[z][n]
                if bits == 8: rgb, op = c.small_rgb(); pix = np.where(op, to8(rgb), -1)
                else: pix = c.small16()
                prev[tag,z,n] = pix; d = packed(pix)
                if size+len(d) > 8000: flush()          # GEOS mag Bloecke bis 8 KB: leichter auszulagern
                body.append('@chunk byte %s%d_%s[] = {\n'%(tag,z,n)+',\n'.join('    '+','.join(map(str,d[i:i+20])) for i in range(0,len(d),20))+'\n};\n\n')
                size += len(d)
            flush()
    out.append('/* Verweise auf die Bilder: [0] = 16 Farben, [1] = mehr; [sz - 2] */\nstatic const optr sprTab[2][3][SP_NUM] = {\n')
    for tag in 'BA':
        out.append('  {\n')
        for z in (2,3,4): out.append('   {\n'+',\n'.join('    '+', '.join('@%s%d_%s'%(tag,z,n) for n in names[i:i+5]) for i in range(0,len(names),5))+'\n   },\n')
        out.append('  },\n')
    out.append('};\n\n/* Breite und Hoehe, damit zum Rechnen kein Bild geladen werden muss */\nstatic const byte sprSize[3][SP_NUM][2] = {\n')
    for z in (2,3,4): out.append('  {\n'+',\n'.join('    '+', '.join('{%d,%d}'%(sets[z][n].w,sets[z][n].h) for n in names[i:i+8]) for i in range(0,len(names),8))+'\n  },\n')
    out.append('};\n')
    (root/'Wuerfelglueck/wgsprite.goh').write_text(''.join(out), newline='\n')
    gp = root/'Wuerfelglueck/wuerfel.gp'; txt = gp.read_text(); a, rest = txt.split('# >>> Bilder\n'); _, e = rest.split('# <<< Bilder\n')
    gp.write_text(a+'# >>> Bilder\n'+''.join('resource %-12s lmem read-only shared\n'%r for r in res)+'# <<< Bilder\n'+e, newline='\n')
    print(len(res), 'Bloecke in wuerfel.gp eingetragen')
    # Kontrollbogen: 1fach und 2fach, je viele und 16 Farben
    pal = {16+i:(17*i,)*3 for i in range(16)}; pal.update({40+36*r+6*g+b:(51*r,51*g,51*b) for r in range(6) for g in range(6) for b in range(6)})
    pal.update({i:c for i,c in enumerate(EGA)}); lut = np.array([pal.get(i,(0,0,0)) for i in range(256)],np.uint8)
    sheet = np.full((2000,900,3),(110,170,220),np.uint8); y = m = 0
    for tag,z in (('A',4),('B',4),('A',2),('B',2)):
        x = 0; y += m+6; m = 0
        for n in names:
            p = prev[tag,z,n]; h,w = p.shape
            if x+w > 900: x = 0; y += m+2; m = 0
            t = sheet[y:y+h,x:x+w]; t[:] = np.where(p[...,None] < 0, t, lut[np.maximum(p,0)]); x += w+3; m = max(m,h)
    Image.fromarray(sheet[:y+m+4]).save(root/'bilder/figuren.png')
if __name__ == '__main__': main()
