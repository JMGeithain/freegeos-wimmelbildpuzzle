#!/usr/bin/env python3
"""Die zwoelf Wimmelbilder.  Aufruf: python3 tools/bilder.py  -> schreibt
Wimmelbildpuzzle/wbdaten.goh (Figuren und Bilder) und bau/*.bin fuer die Vorschau.
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import random, sys, struct, zlib
from pathlib import Path
sys.path.insert(0, str(Path(__file__).parent))
from zeichnen import *
from leute import mensch
from dinge import D
from shapely.geometry import box, Point as Pt, Polygon as Pg

SYM = {}                                          # Schluessel -> (Nummer, Fig)
def sym(key, make):
    if key not in SYM: f = make(); f.bytes = f.data(); SYM[key] = (len(SYM), f)
    return SYM[key]
HAUT = ['#ffcc99']*6+['#ffcccc','#cc9966','#996633','#ffcc99','#663300']
HAAR = ['#663300','#996633','#333333','#ffcc66','#cc6633','#663300','#ffcc33','#999999']
BUNT = ['#cc3333','#3366cc','#339933','#ff9900','#9966cc','#ffcc00','#ff6699','#33cccc','#ffffff','#99cc33','#3399ff','#cc6633','#ff6666','#006699']
DUNKEL = ['#336699','#333366','#663333','#666666','#006666','#333333','#663300','#336633']
WARM = ['#cc3333','#ff9900','#ffcc00','#cc6600','#996633','#993333','#669933','#336699','#cc9966']
KL = {'winter': [('winter','kurz','muetze',0),('mantel','lang','muetze',0),('winter','kurz','muetze',1),('winter','zopf','muetze',1),('mantel','kurz','hut',0),('mantel','dutt','tuch',0)],
      'sommer': [('hose','kurz',None,0),('kleid','lang','stroh',0),('kurz','kurz','kappe',1),('kleid','zopf',None,1),('streifen','locken',None,0),('rock','dutt',None,0),('latz','locken',None,1)],
      'fein':   [('anzug','kurz',None,0),('langkleid','lang',None,0),('hose','kurz',None,1),('kleid','zopf',None,1),('rock','dutt','hut',0),('anzug','glatze',None,0)],
      'herbst': [('winter','kurz','kappe',0),('mantel','lang',None,0),('winter','locken',None,1),('latz','zopf',None,1),('schuerze','dutt','tuch',0),('hose','kurz','stroh',0)],
      'bade':   [('bade','kurz',None,0),('badeanzug','lang',None,0),('bade','locken',None,1),('badeanzug','zopf',None,1),('badeanzug','dutt','stroh',0)]}

class Bild:
    def __init__(s, name, titel, mode, seed, k0=.62, k1=1.12, y0=230, flocken=0):
        s.name, s.titel, s.mode = name, titel, mode; s.R = random.Random(seed); s.grads = []; s.hg = []; s.ob = []; s.belegt = []; s.sperr = []; s.such = []
        s.k0, s.k1, s.y0 = k0*1.2, k1*1.2, y0; s.nbg = 0; s.flocken = flocken
    def k(s, y): return s.k0+(s.k1-s.k0)*max(0, min(1, (y-s.y0)/(880-s.y0)))
    def grad(s, y0, y1, a, b): s.grads.append((y0, y1, a, b))
    def flaeche(s, c, pts, glatt=1, oben=0, sperr=0):
        """Gelaende, Weg, Wasser; glatt: Ecken runden"""
        if glatt:
            from math import ceil
            n = len(pts); q = []
            for i in range(n):
                p0, p1, p2, p3 = pts[(i-1)%n], pts[i], pts[(i+1)%n], pts[(i+2)%n]
                rand = lambda a, b: (a[0] <= 0 and b[0] <= 0) or (a[0] >= 1280 and b[0] >= 1280) or (a[1] >= 880 and b[1] >= 880)
                if rand(p1, p2): q.append(p1); continue
                m = max(2, min(8, int(math.dist(p1, p2)/28)))
                for j in range(m):
                    t = j/m; q.append(tuple(.5*(2*p1[a]+(p2[a]-p0[a])*t+(2*p0[a]-5*p1[a]+4*p2[a]-p3[a])*t*t+(3*p1[a]-p0[a]-3*p2[a]+p3[a])*t**3) for a in (0,1)))
            pts = q
        f = Fig(); f.out = 0; f.poly(c, *pts, o=False); s.nbg += 1
        nr, _ = sym(('bg', s.name, s.nbg), lambda: f)
        (s.ob if oben else s.hg).append((-1e9 if not oben else oben, nr, 0, 0, 64, 0, [40]*6))
        if sperr: s.sperr.append(Pg(pts).buffer(sperr))
        return Pg(pts)
    def farben(s, m=None):
        R = s.R; m = m or s.mode; u = DUNKEL if m in ('winter','herbst') else BUNT
        o = WARM if m == 'herbst' else BUNT
        c = [R.choice(HAUT), R.choice(HAAR), R.choice(o), R.choice(u), R.choice(BUNT), R.choice(['#333333','#663300','#663333','#cc3333'])]
        while c[3] == c[2]: c[3] = R.choice(u)
        return c
    def _put(s, nr, f, x, y, k, fl, col, dy=0, find=None, z=None):
        sc = max(8, min(255, round(64*k))); x, y = round(x), round(y)
        i = 0
        if find: s.such.append(find); i = len(s.such)
        s.ob.append((y+dy if z is None else z, nr, x, y, sc, (1 if fl else 0) | (i << 4), [pal(c) for c in col]))
        w = (f.box[2]-f.box[0])*k; s.belegt.append((x+(f.box[0]+f.box[2])/2*k*(-1 if fl else 1), y, w*.42, max(5, min(w*.2, 26))))
        if find: s.belegt.append((x, y+34*k, w*.5+8, 30*k))    # davor bleibt Platz
    def d(s, name, x, y, k=None, fl=0, col=None, find=None, dy=0, z=None, abs_=0):
        """Ding setzen; Farben: Liste fuer die Plaetze 1..6"""
        nr, f = sym(name, D[name]); k = (1 if k is None else k)*(1 if abs_ else s.k(y))
        c = s.farben('sommer'); 
        for i, v in enumerate(col or []): c[i] = v if v else c[i]
        s._put(nr, f, x, y, k, fl, c, dy, find, z)
    def p(s, pose, x, y, v=None, fl=None, col=None, find=None, k=1, dy=0, z=None, m=None, **kw):
        """Mensch; v = Auswahl aus KL, sonst Zufall; kw ueberschreibt"""
        L = KL[m or s.mode]; v = s.R.randrange(len(L)) if v is None else v%len(L); a = dict(zip(('kleid','hair','hat','kind'), L[v])); 
        if (m or s.mode) in ('sommer',): a['arm'] = 'kurz'
        a.update(kw); key = ('m', pose)+tuple(sorted((q, w) for q, w in a.items() if w is not None))
        nr, f = sym(key, lambda: mensch(pose, **a)); fl = s.R.random() < .5 if fl is None else fl
        c = s.farben(m)
        for i, q in enumerate(col or []): c[i] = q if q else c[i]
        s._put(nr, f, x, y, k*s.k(y), fl, c, dy, find, z)
    def frei(s, x, y, w=10, h=6, sp=1):
        if sp and any(q.contains(Pt(x, y)) for q in s.sperr): return False
        return all(abs(x-a) > (w+b)*.92 or abs(y-e) > (h+g)*.9 for a, e, b, g in s.belegt)
    def verdeckt(s, x, y, w, h):                  # steht schon jemand dahinter?
        return any(abs(x-a) < w+b*.5 and y-h < e < y for a, e, b, g in s.belegt)
    def streu(s, n, fn, x0=15, y0=250, x1=1265, y1=870, w=11, h=7, in_=None, sp=1, tries=400):
        """n-mal fn(x, y) an freien Stellen; in_: nur innerhalb dieser Flaeche"""
        for _ in range(n):
            for _ in range(tries):
                x, y = s.R.uniform(x0, x1), s.R.uniform(y0, y1); k = s.k(y)
                if in_ is not None and not in_.contains(Pt(x, y)): continue
                if s.frei(x, y, w*k, h*k, sp) and not (w >= 20 and s.verdeckt(x, y, w*k, 62*k)): fn(x, y); break
    def leute(s, n, poses, props=(), **kw):
        poses = poses.split(); m = kw.pop('m', None); vs = kw.pop('vs', None)
        def one(x, y):
            p = s.R.choice(poses); s.p(p, x, y, m=m, v=s.R.choice(vs) if vs else None, prop=s.R.choice(props) if props and p in ('hebt','winkt','geht') and s.R.random() < .7 else None)
        s.streu(round(n*1.7), one, **kw)
    def paar(s, x, y, m=None):                    # zwei im Gespraech
        s.p(s.R.choice(['zeigt','steht','haelt','winkt']), x-9*s.k(y), y, fl=0, m=m); s.p(s.R.choice(['zeigt','steht','haelt']), x+9*s.k(y), y+1, fl=1, m=m)
    def dinge(s, n, names, cols=None, **kw):
        names = names.split(); kk = kw.pop('k', 1); w = kw.pop('w', 12)
        s.streu(n, lambda x, y: s.d(s.R.choice(names), x, y, kk*s.R.uniform(.9, 1.12), s.R.random() < .5, s.R.choice(cols) if cols else None), w=w, **kw)
    def bytes(s):
        o = s.hg+sorted(s.ob, key=lambda t: t[0])
        rgb = lambda c: bytes(int(c[i:i+2], 16) for i in (1, 3, 5))
        return struct.pack('<HH', len(s.grads), len(o))+b''.join(struct.pack('<hh', a, b)+rgb(c)+rgb(e) for a, b, c, e in s.grads) + \
            b''.join(struct.pack('<HhhBB', nr, x, y, k, fl)+bytes(pal(v) for v in c) for _, nr, x, y, k, fl, c in o)

H1 = [None,None,'#ffcc99','#993333','#ffff99','#663300']; H2 = [None,None,'#ffffcc','#cc6633','#ffff99','#336633']; H3 = [None,None,'#cc9999','#663333','#ffff99','#333333']; H4 = [None,None,'#99cccc','#993333','#ffff99','#663300']; H5 = [None,None,'#ffcc66','#996633','#ffff99','#663300']
K1 = [None,None,'#ffffcc','#993333','#ffcc33','#663300']
def tag(l): return [q if q != '#ffff99' else '#99ccff' for q in l]
BILDER = []
def bild(fn): BILDER.append(fn); return fn

@bild
def advent():
    s = Bild('advent', 'Advent', 'winter', 11, flocken=1)
    s.grad(0, 250, '#000033', '#333399'); s.grad(250, 880, '#99aadd', '#eef2ff')
    for i in range(34): s.d('sternchen', s.R.randrange(1280), s.R.randrange(150), s.R.uniform(.6,1.5), z=-900, abs_=1)
    s.d('mond', 1130, 60, 1.3, z=-899, abs_=1)
    s.flaeche('#6699cc', [(0,215),(160,170),(330,205),(520,160),(740,200),(930,165),(1130,205),(1280,175),(1280,300),(0,300)])
    s.flaeche('#cce0ff', [(0,262),(300,238),(640,250),(980,236),(1280,258),(1280,420),(0,420)])
    for x in range(20, 1280, 74): s.d('schneetanne', x+s.R.randrange(-14,14), 236+s.R.randrange(-14,10), .8, z=-500+x*.01)
    s.flaeche('#ffffcc', [(330,560),(480,470),(800,470),(960,560),(900,680),(640,730),(380,670)]); s.flaeche('#ffeecc', [(420,560),(530,510),(760,510),(870,560),(800,640),(640,665),(480,630)])
    for i, (n, x, y, c, k) in enumerate((('schneehaus1',70,322,H1,1.5),('schneehaus3',178,318,H3,1.5),('schneehaus2',302,320,H2,1.45),('schneehaus3',985,318,H4,1.5),('schneehaus2',1098,322,H5,1.45),('schneehaus1',1218,320,H3,1.5))): s.d(n, x, y, k, i%2, c)
    s.d('schneekirche', 600, 335, 1.75, col=K1)
    for x,y in ((118,318),(250,322),(1040,322),(1160,322)): s.d('laterne', x, y+12)
    s.d('schwibbogen', 438, 334, 1.2, find='den Schwibbogen')
    s.d('pyramide', 330, 520, 1.6, find='die Weihnachtspyramide'); s.d('adventskranz', 640, 610, 2.2); s.d('christbaum', 900, 480, 1.9)
    for i,(n,x,y) in enumerate((('bude_lebkuchen',80,455),('bude_kerzen',195,440),('bude_wurst',1050,440),('bude_kugeln',1180,455),('bude_kuchen',70,650),('bude_kugeln',1215,650),('bude_lebkuchen',470,440),('bude_obst',780,430))): s.d(n, x, y, 1.25, 0, [None,None,('#cc3333','#339966','#3366cc','#cc6600')[i%4]])
    for x in (300, 520, 1000): s.d('lichterkette', x, 372, 1.5, z=371)
    s.d('herrnhuter', 545, 300, 1.3, col=[None,None,'#cc3333'], z=400, find='den Herrnhuter Stern'); 
    s.p('hebt', 700, 520, kleid='kutte', hair='kurz', hat='mitra', kind=0, bart=2, prop='bischofsstab', col=[None,'#ffffff','#cc3333'], fl=0, k=1.15, find='den Nikolaus'); s.p('jubelt', 738, 528, 2); s.p('zeigt', 762, 520, 3, fl=1); s.p('hebt', 672, 530, 3, prop='geschenk'); 
    for i,q in enumerate(('posaune','trompete','posaune','tuba','trompete')): s.p('blaest' if q != 'tuba' else 'haelt', 180+i*30, 580+(i%2)*14, (0,1,4,0,5)[i], fl=0, prop=q)
    s.p('winkt', 345, 600, 0, fl=1); s.paar(560, 560); s.paar(440, 575)
    s.d('bank', 1080, 560); s.p('sitzt', 1070, 562, 1, dy=2); s.p('sitzt', 1090, 562, 4, dy=2)
    s.d('schneemann', 100, 800, 1.3); s.p('jubelt', 150, 812, 2); s.p('kniet', 60, 815, 3, fl=0); s.d('schneemann', 1130, 790, 1.1); s.p('traegt', 1080, 800, 3, fl=0, prop='geschenk')
    s.d('esel', 860, 770, 1.1, 1); s.d('schaf', 910, 785); s.d('schaf', 820, 800); s.d('schlittler2', 520, 800, 1.1); s.p('zieht', 590, 806, 0, fl=0)
    s.d('igel', 1006, 690, .8, find='den Igel'); s.d('raeuchermann', 270, 668, .8, find='das Räuchermännchen'); s.d('stiefel', 1228, 760, .8, find='den Stiefel'); s.d('nussknacker', 1010, 850, .8, find='den Nussknacker'); s.d('maus', 385, 846, 1.2, find='die Maus')
    s.d('hund', 460, 700, fl=1); s.d('katze', 950, 620)
    s.leute(76, 'steht geht winkt hebt traegt zieht zeigt haelt geht rennt', ('laterne','korb','ballon','brezel','krug','kerze','stern'), y0=375)
    s.dinge(14, 'schneehaufen', y0=380, w=16); s.dinge(6, 'geschenke', y0=560); s.dinge(6, 'schneetanne', y0=600, k=.8)
    return s

@bild
def weihnachten():
    s = Bild('weihnachten', 'Weihnachten', 'winter', 22, .7, 1.1, 250, flocken=1)
    s.grad(0, 420, '#000033', '#3355aa'); s.grad(420, 880, '#aabbee', '#f4f7ff')
    for i in range(46): s.d('sternchen', s.R.randrange(1280), s.R.randrange(330), s.R.uniform(.6,1.6), z=-900, abs_=1)
    s.flaeche('#99bbee', [(0,380),(200,330),(420,372),(700,322),(980,368),(1280,330),(1280,520),(0,520)]); s.flaeche('#ddeeff', [(0,450),(300,420),(700,440),(1280,425),(1280,620),(0,620)])
    # Puppenhaus: links, aufgeschnitten
    L, T, Rr = 40, 150, 640; w = ('#ffcc99','#99cc99','#ffffcc','#ff9999','#99ccff','#cc99cc')
    s.flaeche('#663333', [(L-40,T+4),(L+110,18),(Rr-110,18),(Rr+40,T+4)], 0, oben=1); s.flaeche('#ffffff', [(L-40,T+4),(L+110,14),(Rr-110,14),(Rr+40,T+4),(Rr-20,T-14),(Rr-90,60),(L+140,56),(L+20,T-16)], 0, oben=2); s.flaeche('#cc6633', [(L+170,T),(L+230,64),(Rr-230,64),(Rr-170,T)], 0, oben=3)
    s.flaeche('#663300', [(L-8,T),(Rr+8,T),(Rr+8,700),(L-8,700)], 0, oben=4)
    for r in range(3):
        y0, y1 = T+8+r*182, T+8+r*182+174
        for c in range(2):
            x0 = L+(c*(302)); x1 = x0+298; s.flaeche(w[r*2+c], [(x0,y0),(x1,y0),(x1,y1),(x0,y1)], 0, oben=5); s.flaeche('#996633', [(x0,y1-34),(x1,y1-34),(x1,y1),(x0,y1)], 0, oben=6)
    s.sperr.append(box(L-20, 0, Rr+20, 705)); kk = 1.35
    F = [T+174+r*182 for r in range(3)]; I = lambda **k: k
    def r_(n, x, r, k=1., fl=0, col=None, find=None, dz=0): s.d(n, x, F[r]-8+dz, k*1.15, fl, col, find, z=100+r*10+dz*.2, abs_=1)
    def m_(pose, x, r, v, fl=0, m='fein', dz=0, find=None, **kw): s.p(pose, x, F[r]-4+dz, v, fl, m=m, z=101+r*10+dz*.2, k=1.12/s.k(F[r]-4+dz), find=find, **kw)
    s.d('schwibbogen', 340, T-3, 1.1, z=90, abs_=1); s.d('katze', 428, T-2, .8, z=91, abs_=1)
    r_('bett', 90, 0, 1.5, 0, [None,None,'#3366cc',None,'#ffcc00']); r_('regal', 170, 0, 1.5); m_('jubelt', 225, 0, 2); m_('rennt', 280, 0, 3); r_('schaukelpferd', 310, 0, .9, 0, ['#cc9966'], dz=4)
    r_('klavier', 385, 0, 1.6); m_('sitzt', 412, 0, 1, 1, dz=5); m_('haelt', 460, 0, 0, prop='buch'); m_('haelt', 490, 0, 3, prop='buch'); m_('hebt', 528, 0, 0, prop='geige'); m_('haelt', 565, 0, 4, prop='buch'); m_('haelt', 598, 0, 2, prop='buch')
    r_('christbaum', 300, 1, 1.42); r_('geschenke', 290, 1, 1.2, dz=8); r_('kamin', 85, 1, 1.5); m_('kniet', 238, 1, 2, dz=6); m_('jubelt', 205, 1, 3, dz=2); m_('traegt', 160, 1, 0, prop='geschenk', dz=3); m_('boden', 128, 1, 2, dz=8)
    r_('eisenbahn', 395, 1, 1.05, 0, [None,None,'#cc3333'], dz=8); m_('kniet', 372, 1, 2, dz=1); m_('sitzt', 470, 1, 5, dz=0, bart=2); r_('regal', 610, 1, 1.45, dz=-6); m_('haelt', 520, 1, 1, prop='geschenk'); m_('steht', 555, 1, 4); r_('nussknacker', 585, 1, .8, dz=6, find='den Nussknacker'); m_('hebt', 438, 1, 0, prop='fotoapparat', dz=-2)
    r_('ofen', 80, 2, 1.7); m_('traegt', 135, 2, 5, m='herbst', kleid='schuerze', hat=None, prop='torte'); r_('tisch', 215, 2, 1.7, 0, [None,None,'#cc3333']); r_('gaensebraten', 214, 2, 1.15, dz=-34, find='den Gänsebraten'); m_('hebt', 280, 2, 4, 1, m='herbst', hat=None, prop='krug'); m_('zeigt', 312, 2, 3, 1); r_('maus', 158, 2, 1.1, dz=6, find='die Maus')
    r_('festtafel', 430, 2, 1.7, 0, [None,None,'#339966']); m_('sitzt', 372, 2, 0, 0, dz=2); m_('sitzt', 490, 2, 1, 1, dz=2); m_('hebt', 425, 2, 5, prop='wein', dz=-10); m_('hebt', 545, 2, 0, prop='kerze'); r_('hund', 590, 2, 1.1, 1, ['#cc9966']); m_('jubelt', 455, 2, 2, dz=-9)
    # Kirche und Stall
    s.sperr.append(box(985, 520, 1240, 700))
    s.d('schneekirche', 905, 470, 2.1, col=K1, z=400)
    for i in range(12): s.p('geht', 700+i*24+(i%2)*7, 505+(i%3)*9, i%6, fl=0 if i < 7 else 1, prop='kerze' if i%3 == 0 else None)
    s.d('stall', 1105, 690, 2.5, z=600); s.d('krippe', 1105, 690, 1.35); s.p('kniet', 1062, 688, kleid='langkleid', hair='lang', hat='tuch', kind=0, col=['#ffcc99','#663300','#3366cc',None,'#3399ff'], fl=0); s.p('steht', 1150, 684, kleid='langkleid', hair='kurz', hat=None, kind=0, bart=1, prop='hirtenstab', col=['#ffcc99','#663300','#996633'], fl=1)
    s.d('esel', 1020, 680, 1.1, 0, z=640); s.d('kuh', 1195, 682, .95, 1, ['#996633'], z=640); s.p('jubelt', 1180, 470, kleid='engel', hair='lang', hat='heilig', kind=0, extra='fluegel', col=[None,'#ffcc33'], find='den Engel', k=1.1)
    for i,(x,y,c) in enumerate(((800,700,'#cc3333'),(840,712,'#3366cc'),(880,700,'#339933'))): s.p('traegt', x, y, kleid='langkleid', hair='kurz', hat='krone', kind=0, prop='geschenk', bart=i%2, col=[('#ffcc99','#663300','#cc9966')[i],None,c], fl=0)
    s.p('steht', 950, 750, kleid='kutte', hair='kurz', hat='hut', kind=0, prop='hirtenstab', bart=1, col=[None,None,'#996633',None,'#663300'], fl=0); s.p('kniet', 990, 770, kleid='kutte', hair='kurz', hat=None, kind=0, col=[None,None,'#cc9966'], fl=0)
    for x,y in ((930,790),(975,805),(1020,790),(1060,810),(1110,790),(1150,812),(1230,790)): s.d('schaf' if x%2 else 'schaf', x, y, .9, x%3 == 0)
    s.d('lamm', 1004, 822, find='das Lämmchen'); s.d('herrnhuter', 672, 250, 1.1, col=[None,None,'#ffcc00'], find='den Herrnhuter Stern', abs_=1); s.d('laterne', 705, 640, 1.3)
    for i,q in enumerate(('posaune','trompete','posaune','tuba')): s.p('blaest' if q != 'tuba' else 'haelt', 716+i*27, 786+(i%2)*12, (0,1,4,0)[i], fl=0, prop=q)
    s.d('schneemann', 90, 820, 1.2); s.p('jubelt', 135, 830, 2); s.d('schlittler1', 250, 800, 1.1); s.p('zieht', 310, 806, 1, fl=0); s.d('futterhaus', 400, 790, 1.1); s.d('reh', 470, 800, fl=1, find='das Reh'); s.d('fuchs', 570, 846, find='den Fuchs')
    for x,y in ((20,750),(660,760),(1262,560),(690,420),(750,440),(1060,450),(1250,440)): s.d('schneetanne', x, y, 1.1)
    s.leute(18, 'geht steht winkt traegt rennt hebt', ('geschenk','laterne','stern'), y0=715); s.dinge(12, 'schneehaufen', y0=560, w=16); s.dinge(7, 'schneetanne hase vogel', [['#ffffff',None,None,None,'#cc3333']], y0=720)
    return s

@bild
def winter():
    s = Bild('winter', 'Winter', 'winter', 33, .5, 1.12, 160, flocken=1)
    s.grad(0, 200, '#66aaee', '#ddeeff'); s.grad(200, 880, '#e6eeff', '#ffffff')
    s.d('sonne', 1120, 62, 1, z=-999, abs_=1); s.flaeche('#99bbdd', [(0,190),(130,90),(230,150),(380,50),(520,160),(640,100),(800,180),(960,80),(1110,170),(1280,95),(1280,300),(0,300)], 0); s.flaeche('#ffffff', [(330,85),(380,50),(430,90),(405,100),(380,88),(355,105)], 0); s.flaeche('#ffffff', [(915,112),(960,80),(1008,110),(980,122),(955,108),(935,124)], 0); s.flaeche('#ffffff', [(98,113),(130,90),(165,114),(140,118),(120,112)], 0)
    piste = s.flaeche('#eef4ff', [(0,210),(200,170),(470,215),(760,185),(1280,215),(1280,520),(0,560)]); s.flaeche('#ffffff', [(0,330),(260,250),(520,330),(700,470),(380,560),(0,560)]); s.flaeche('#ddeaff', [(700,330),(980,270),(1280,340),(1280,520),(760,500)])
    see = s.flaeche('#99ccee', [(330,640),(470,555),(700,535),(930,560),(1060,640),(980,745),(720,790),(450,760)]); see2 = s.flaeche('#cceeff', [(365,642),(490,575),(700,555),(910,578),(1020,642),(950,728),(720,768),(470,740)])
    for a in (((420,640),(560,605),(700,640),(560,625)),((640,700),(800,670),(930,690),(800,685)),((720,600),(840,590),(900,620),(830,602))): s.flaeche('#ffffff', list(a))
    s.sperr.append(see.buffer(6))
    for i,(n,x,y,c) in enumerate((('schneehaus4',90,262,H1),('schneehaus1',180,252,H2),('schneehaus4',1190,270,H5),('schneehaus2',1080,262,H4),('schneekirche',640,268,K1),('schneehaus4',560,268,H3),('schneehaus1',800,262,H1))): s.d(n, x, y, 1.45, i%2, tag(c))
    for i in range(30): x = s.R.randrange(1280); s.d('schneetanne', x, 235+s.R.randrange(0,46), 1.05) if s.frei(x, 250, 16, 14) else None
    s.d('iglu', 130, 640, 1.7); s.p('kniet', 88, 668, 2, fl=0); s.p('boden', 180, 662, 3)
    # Pisten
    for i,(x,y) in enumerate(((120,330),(230,300),(330,360),(200,410),(420,420),(320,470),(90,450),(500,390),(560,480),(410,310))): s.p('faehrt', x, y, i%4, fl=i%2, extra='ski', hat='helm' if i%3 else 'muetze')
    for i,(x,y) in enumerate(((820,340),(930,310),(1010,370),(1120,350),(890,410),(1190,420),(1060,440),(780,430),(960,470))): s.d('schlittler'+'12'[i%2], x, y, 1.05, i%2)
    s.p('faellt', 1150, 490, 0, extra=None); s.p('zieht', 1220, 500, 1, fl=1); s.d('schlitten', 1250, 503, 1, 1)
    # Eis
    for i in range(26): s.streu(1, lambda x, y: s.p(('gleitet','gleitet','tanzt','gleitet','faellt','winkt')[i%6], x, y, extra='kufen'), in_=see2.buffer(-14), sp=0, w=12, h=8)
    s.d('fisch_loch', 1010, 690, 1.6, dy=-20); s.p('sitzt', 985, 695, 0, fl=0, prop='angel', k=1.1); s.d('eimer', 962, 705, 1, 0, [None,None,'#cc3333',None,'#99ccff'], find='den Eimer')
    # unten: Schneemaenner, Schneeballschlacht
    s.d('schneemann', 90, 800, 1.4); s.p('hebt', 135, 812, 2, fl=1, prop='besen'); s.d('schneemann', 240, 850, 1.15); s.p('kniet', 200, 862, 3, fl=0); s.d('schneemann', 1170, 640, 1.2); s.p('zeigt', 1130, 652, 1, fl=0)
    s.flaeche('#ccddff', [(1000,850),(1010,815),(1040,822),(1070,810),(1100,822),(1130,812),(1140,850)], 0, oben=852); s.p('hebt', 1040, 840, 2, fl=1, prop='schneeball'); s.p('hebt', 1080, 838, 3, fl=1, prop='schneeball'); s.p('hebt', 880, 850, 0, fl=0, prop='schneeball'); s.p('rennt', 920, 838, 2, fl=0); s.p('hebt', 845, 862, 1, fl=0, prop='schneeball')
    s.d('futterhaus', 330, 820, 1.3); [s.d('vogel', x, y, 1, i%2, ['#996633',None,None,None,'#cc3333']) for i,(x,y) in enumerate(((300,838),(352,845),(372,832)))]
    s.d('bude_wurst', 1200, 760, 1.25, 0, [None,None,'#cc3333']); s.paar(1140, 772); s.d('bude_kuchen', 500, 860, 1.2, 0, [None,None,'#3366cc'])
    s.d('kutsche', 640, 500, 1.1, 0, [None,None,'#336633']); s.d('pferd', 705, 505, 1, 0, ['#996633','#333333'])
    s.d('hirsch', 30, 540, .9, find='den Hirsch'); s.d('fuchs', 1240, 590, .8, 1, find='den Fuchs'); s.d('eichhorn', 420, 500, .9, find='das Eichhörnchen'); s.d('hase', 700, 850, .9, 0, ['#ffffff'], find='den Schneehasen'); s.d('maus', 1236, 850, 1.2, find='die Maus'); s.d('eule', 20, 700, .9, find='die Eule'); s.p('hebt', 590, 850, 4, fl=0, prop='fotoapparat', find='den Fotografen')
    s.leute(44, 'geht steht winkt rennt zieht zeigt hebt jubelt', ('schneeball','korb','laterne'), y0=300); s.dinge(14, 'schneetanne schneebaum', y0=460, w=18); s.dinge(14, 'schneehaufen', y0=440, w=16)
    return s

@bild
def ostern():
    s = Bild('ostern', 'Ostern', 'sommer', 44, flocken=2)
    s.grad(0, 220, '#66bbff', '#e0f4ff'); s.grad(220, 880, '#99dd77', '#bbee88'); s.d('sonne', 1160, 66, 1, z=-999, abs_=1)
    for x,y,k in ((180,60,1.6),(520,40,1.2),(820,80,1.5)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#66bb77', [(0,210),(200,160),(450,205),(700,150),(950,200),(1280,160),(1280,330),(0,330)]); s.flaeche('#99cc66', [(0,275),(300,235),(620,262),(960,232),(1280,262),(1280,400),(0,400)])
    weg = s.flaeche('#ffeebb', [(560,300),(610,300),(700,420),(560,560),(660,700),(860,880),(700,880),(520,720),(430,560),(570,420)]); 
    bach = s.flaeche('#66bbee', [(1280,470),(1150,500),(1040,590),(1080,700),(1000,880),(1090,880),(1160,710),(1120,600),(1200,530),(1280,510)], sperr=5)
    for i,(n,x,y,c,k) in enumerate((('haus1',90,300,H1,1.4),('haus4',200,296,H5,1.4),('haus2',330,300,H2,1.4),('haus3',900,296,H4,1.35),('haus1',1010,300,H3,1.4),('haus4',1120,292,H1,1.4),('haus2',1230,298,H5,1.35))): s.d(n, x, y, k, i%2, tag(c))
    s.d('kirche', 560, 318, 1.8, col=tag(K1))
    s.d('osterbrunnen', 330, 480, 2); s.d('eierbaum', 930, 480, 2); s.d('osterfeuer', 130, 470, 1.6); s.paar(190, 480); s.paar(75, 490)
    for i in range(5): s.d('osterreiter' if i != 1 else 'osterreiter2', 690+i*62, 372+(i%2)*8, 1.05, 1, [('#996633','#ffffff','#663300','#cc9966','#999999')[i],'#333333','#333333',None,'#cc3333'])
    s.d('osterhase', 640, 610, 1.5, 0, ['#cc9966',None,'#3366cc'], find='den Osterhasen'); s.d('osterhase', 250, 700, 1.2, 1, ['#999999',None,'#cc3333']); s.d('osterhase', 940, 700, 1.2, 0, ['#ffffff',None,'#339933'])
    s.d('tisch', 200, 770, 1.7, 0, [None,None,'#ffcc00']); [s.d('osterei', 175+i*13, 743, 1, 0, [c,None,None,None,'#ffffff'], z=771) for i,c in enumerate(('#ff6666','#3399ff','#ffcc00','#66cc33','#cc66cc'))]; s.p('hebt', 135, 780, 3, fl=0, prop='pinsel'); s.p('hebt', 262, 778, 2, fl=1, prop='pinsel'); s.p('haelt', 200, 752, 5)
    s.d('picknick', 780, 800, 1.6, 0, [None,None,'#cc3333']); s.p('boden', 725, 800, 0, fl=0); s.p('boden', 845, 800, 1, fl=1); s.p('jubelt', 790, 760, 2)
    for x,y in ((420,640),(465,655),(380,665),(445,690)): s.d('schaf', x, y, 1, x%2)
    s.d('lamm', 410, 700); s.d('lamm', 350, 690, fl=1); s.p('steht', 500, 650, 0, prop='hirtenstab', fl=1)
    [s.d(n, x, y, 1, i%2, [c]) for i,(n,x,y,c) in enumerate((('huhn',60,620,'#ffffff'),('huhn',100,640,'#cc6633'),('hahn',45,655,None),('huhn',140,620,'#996633'),('gans',80,690,'#ffffff')))]
    [s.d('kueken', 95+i*14, 662+(i%2)*6, .9) for i in range(5)]
    s.d('ente', 1060, 640, 1, 0, ['#996633',None,None,None,'#336633']); s.d('ente', 1115, 760, 1, 1, ['#ffffff',None,None,None,'#ffffff'])
    s.d('eiernest', 1240, 700, .9, find='das Nest mit drei Eiern'); s.d('igel', 545, 850, .9, find='den Igel'); s.d('maus', 1210, 850, 1.2, find='die Maus'); s.d('froschkoenig', 1180, 640, .9, find='den Froschkönig'); s.d('storch', 1240, 560, .9, 1, find='den Storch'); s.d('hund', 610, 480, 1, 0, ['#663300'], find='den Hund'); s.p('hebt', 480, 400, 4, fl=0, prop='fernrohr', find='den Mann mit Fernrohr')
    for i in range(12): s.streu(1, lambda x, y: s.d('bluetenbaum', x, y, 1.05, 0, [None,None,('#66cc33','#99cc33','#ff99cc','#ffffff')[i%4],None,('#ffffff','#ff99cc','#ffffff','#ff99cc')[i%4]]), y0=330, w=30, h=14)
    s.leute(52, 'geht rennt bueckt kniet winkt jubelt zeigt hebt steht traegt', ('korb','ei','blumen','ei','korb'), y0=350)
    s.dinge(7, 'hase', [['#cc9966'],['#999999'],['#ffffff']], y0=350); s.dinge(8, 'busch', [[None,None,'#339933'],[None,None,'#66cc33']], y0=360, w=20)
    s.dinge(34, 'osterei', [[c,None,None,None,e] for c,e in (('#ff3333','#ffff66'),('#3366ff','#ffffff'),('#ffcc00','#cc3333'),('#cc33cc','#ffffff'),('#ff9900','#3366ff'))], y0=400, w=5, h=3)
    s.dinge(60, 'tulpe glocke glocke margerite', [['#cc3333',None,None,None,'#ffcc00'],['#ffffff',None,None,None,'#ffcc00'],['#ffcc00',None,None,None,'#ff9900']], y0=390, w=4, h=3)
    s.dinge(8, 'falter', [['#ffcc00',None,None,None,'#ff9900'],['#3399ff',None,None,None,'#ffffff']], y0=330, w=5)
    return s

@bild
def fruehling():
    s = Bild('fruehling', 'Frühling', 'sommer', 55, flocken=2)
    s.grad(0, 220, '#77ccff', '#eefaff'); s.grad(220, 880, '#88cc55', '#aadd66'); s.d('sonne', 100, 62, 1, z=-999, abs_=1)
    for x,y,k in ((300,50,1.4),(700,70,1.7),(1050,45,1.3)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#77bb88', [(0,190),(220,150),(480,200),(720,160),(1000,205),(1280,165),(1280,330),(0,330)]); s.flaeche('#ffdd33', [(700,235),(900,205),(1130,235),(1080,275),(760,280)]); s.flaeche('#99cc55', [(0,268),(340,240),(700,275),(1280,262),(1280,420),(0,420)])
    s.flaeche('#ffeebb', [(0,420),(320,400),(640,440),(980,400),(1280,430),(1280,465),(980,440),(640,480),(320,440),(0,462)]); s.flaeche('#ffeebb', [(610,455),(660,455),(720,640),(690,880),(620,880),(650,640)])
    teich = s.flaeche('#336699', [(780,680),(880,610),(1060,600),(1200,660),(1190,760),(1040,810),(860,790)]); t2 = s.flaeche('#66bbee', [(795,684),(888,622),(1055,612),(1184,664),(1172,752),(1035,798),(865,778)]); s.sperr.append(teich.buffer(4))
    for i in range(5): s.flaeche('#663300', [(60,560+i*46),(420,550+i*46),(428,578+i*46),(50,590+i*46)], 0)
    s.d('scheune', 180, 372, 1.9, 0, [None,None,None,'#663333']); s.d('haus2', 400, 356, 1.7, 0, tag(H2)); s.d('windmuehle', 640, 330, 1.7, col=[None,None,None,'#993333',None,'#663300']); s.d('haus1', 1010, 340, 1.4, 0, tag(H1)); s.d('haus4', 1130, 335, 1.4, 1, tag(H5)); s.d('kirche', 830, 325, 1.2, col=tag(K1)); s.d('haus3', 1235, 340, 1.35, 0, tag(H4))
    s.d('nest', 425, 260, 1, z=357, find='das Storchennest'); s.d('traktor', 500, 430, 1.5, 0, [None,None,'#339933'])
    cs = ('#cc3333','#ffcc00','#ff66cc','#ff9900','#9966cc')
    for i in range(5):
        for j in range(15): x = 78+j*24; s.d('tulpe' if i < 3 else 'salat', x+(i%2)*8, 582+i*46, 1.15 if i < 3 else 1.1, 0, [cs[i]])
    s.p('bueckt', 150, 690, 5, fl=0, z=684); s.p('hebt', 300, 600, 1, fl=1, prop='giess', z=600); s.p('hebt', 380, 740, 0, fl=0, prop='rechen'); s.p('kniet', 90, 780, 3, fl=0); s.p('hebt', 230, 640, 6, prop='schaufel', z=640); s.d('vogelscheuche', 440, 640, 1.2, col=[None,None,'#cc6633'], find='die Vogelscheuche')
    [s.d('zaun', 40+i*62, 842, 1, 0, [None,None,'#ffffff']) for i in range(8)]
    for x,y,n in ((860,690,'schwan'),(930,730,'ente'),(980,700,'ente'),(1040,750,'ente'),(1100,690,'schwan'),(900,760,'seerose'),(1000,640,'seerose'),(1130,740,'seerose'),(1070,660,'ente'),(840,725,'seerose')): s.d(n, x, y, 1, x%3 == 0, ['#996633',None,None,None,'#336633'])
    [s.d('kueken', 1002+i*15, 758, .7) for i in range(3)]; s.d('steg', 1190, 700, 1.2, 0); s.p('sitzt', 1165, 694, 2, fl=1, prop='angel'); s.d('frosch', 800, 660); s.d('frosch', 1030, 820); s.d('froschkoenig', 1170, 792, .9, find='den Froschkönig')
    [s.d('schilf', x, y, 1.2) for x,y in ((770,700),(790,730),(1210,720),(1200,768),(850,800),(1080,612))]
    for x,y in ((870,500),(920,520),(980,495),(1040,530),(830,540)): s.d('schaf', x, y, 1, x%3 == 0)
    for x,y in ((890,545),(950,550),(1010,560),(900,470)): s.d('lamm', x, y, 1, x%4 == 0)
    s.d('kuh', 1130, 500, 1.15, 0, ['#663300']); s.d('kuh', 1220, 530, 1.15, 1, ['#333333']); s.d('pferd', 1210, 600, .8, 1, ['#996633','#333333'])
    [s.d('radler'+str(i%5+1), x, y, 1, 0) for i,(x,y) in enumerate(((60,445),(290,436),(760,468),(1090,440)))]; s.d('schaukel', 550, 600, 1.4, 0, [None,None,'#ff66cc','#ff66cc']); s.d('bienenkorb', 510, 770, 1.1); s.d('bienenkorb', 550, 780, 1.1); [s.d('biene', 500+i*16, 730+(i*7)%18, .9, i%2) for i in range(5)]
    s.d('leiter', 740, 850, 1.3); s.d('picknick', 560, 700, 1.4, 0, [None,None,'#3366cc']); s.p('boden', 505, 700, 0, fl=0); s.p('boden', 620, 702, 1, fl=1)
    s.d('igel', 1240, 856, .9, find='den Igel'); s.d('maus', 30, 512, 1.2, find='die Maus'); s.d('schnecke', 470, 850, 1, 0, ['#cc9966'], find='die Schnecke'); s.d('marienkaefer', 900, 842, .9, find='den Marienkäfer'); s.d('eichhorn', 730, 580, .9, find='das Eichhörnchen')
    [s.d(n, x, y, 1, i%2, [c]) for i,(n,x,y,c) in enumerate((('huhn',230,405,'#ffffff'),('huhn',270,412,'#cc6633'),('hahn',310,406,None),('huhn',90,400,'#996633'),('gans',40,398,'#ffffff'),('schwein',130,402,None)))]
    for i in range(14): s.streu(1, lambda x, y: s.d('bluetenbaum' if i%3 else 'birke', x, y, 1.1, 0, [None,None,('#99cc33','#ff99cc','#ffffff')[i%3],None,('#ffffff','#ffffff','#ff99cc')[i%3]]), y0=330, w=28, h=14)
    s.leute(34, 'geht rennt winkt jubelt zeigt hebt steht tanzt', ('blumen','korb','schaufel','ballon','milch'), y0=390)
    s.dinge(8, 'busch bluetenbusch', [[None,None,'#339933',None,'#ff99cc'],[None,None,'#66cc33',None,'#ffff66']], y0=400, w=20)
    s.dinge(60, 'glocke margerite krokus', [['#ffffff',None,None,None,'#ffcc00'],['#cc66ff',None,None,None,'#ffcc00'],['#ffcc00',None,None,None,'#ff9900']], y0=440, w=4, h=3); s.dinge(12, 'falter', [['#ffcc00',None,None,None,'#ff9900'],['#3399ff',None,None,None,'#ffffff'],['#ffffff',None,None,None,'#ffcc00']], y0=290, w=5); s.dinge(5, 'hase', [['#cc9966'],['#999999']], y0=450)
    return s

@bild
def himmelfahrt():
    s = Bild('himmelfahrt', 'Himmelfahrt', 'sommer', 66, .55, 1.12, 200)
    s.grad(0, 260, '#3399ff', '#ddf2ff'); s.grad(260, 880, '#88cc66', '#aadd77'); s.d('sonne', 640, 56, 1.1, z=-999, abs_=1)
    for x,y,k in ((110,130,1.5),(420,60,1.7),(860,56,1.8),(1200,120,1.4),(540,120,1.1),(760,130,1.1)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#77aacc', [(0,240),(180,180),(360,235),(560,190),(800,230),(1050,175),(1280,225),(1280,380),(0,380)]); s.flaeche('#77bb66', [(0,300),(200,270),(480,300),(800,280),(1280,290),(1280,440),(0,440)])
    berg = s.flaeche('#99cc55', [(330,520),(480,330),(600,262),(700,255),(820,320),(960,500),(900,600),(400,600)]); s.flaeche('#aadd66', [(400,560),(520,360),(620,290),(690,285),(770,350),(860,520),(820,590),(450,590)])
    s.flaeche('#ffeebb', [(0,560),(260,570),(480,620),(760,640),(1060,600),(1280,560),(1280,605),(1060,650),(760,690),(480,668),(260,615),(0,605)]); s.flaeche('#ffeebb', [(640,650),(560,560),(720,480),(620,400),(650,300),(664,300),(650,400),(752,480),(610,560),(690,650)])
    s.d('bergkreuz', 660, 296, 1.9, find='das Gipfelkreuz')
    for i,(n,x,y,c,k) in enumerate((('haus4',80,330,H1,1.3),('haus1',170,326,H5,1.3),('kirche',1120,335,K1,1.6),('haus2',980,325,H2,1.2),('haus1',1240,330,H4,1.3),('haus4',290,325,H2,1.2))): s.d(n, x, y, k, i%2, tag(c))
    for x,y,k,a,b in ((150,215,1.15,'#cc3333','#ffcc00'),(1010,190,1.3,'#3366cc','#ffffff'),(330,160,.9,'#339933','#ffcc00'),(910,140,.7,'#ff9900','#cc33cc'),(1230,210,.8,'#cc3333','#ffffff')): s.d('heissluft', x, y, k, col=[None,None,a,None,b], z=-400, abs_=1)
    # Gottesdienst am Hang
    s.d('altar', 660, 430, 1.25, col=[None,None,'#ffffff']); s.p('jubelt', 690, 420, kleid='talar', hair='kurz', hat=None, kind=0, fl=0, find='den Pfarrer', col=[None,'#663300']); 
    for r in range(4):
        for i in range(9+r): x = 660+(i-(8+r)/2)*(30+r*2); s.p('steht' if (i+r)%3 else 'haelt', x+(r%2)*9, 470+r*28, view='h' if (i+r)%3 else 'v', prop=None if (i+r)%3 else 'buch', hat=None if i%2 else 'stroh', k=1) if abs(x-660) > 12 else None
    for i,q in enumerate(('trompete','posaune','tuba','posaune','trompete','posaune')): s.p('blaest' if q != 'tuba' else 'haelt', 770+i*27, 405+i*13, i%2*4, fl=1, prop=q, hat=None, k=1.05)
    # Ausfluegler
    for i,x in enumerate((90,200,760,880)): s.d('bollerwagen', x, 640 if x < 500 else 690, 1.15, 0); s.p('zieht', x+48, 642 if x < 500 else 692, 0, fl=0, hat=('hut','stroh','kappe','hut')[i]); s.p('geht', x+75, 636 if x < 500 else 686, 4, fl=0, prop='wanderstab', hat='hut')
    [s.d('radler'+str(i%5+1), x, y, 1, 0) for i,(x,y) in enumerate(((330,612),(420,640),(1000,650),(1090,632),(1180,612),(30,592)))]
    for x,y,c in ((160,770,'#cc3333'),(420,800,'#3366cc'),(980,790,'#339933')): s.d('picknick', x, y, 1.5, 0, [None,None,c]); s.p('boden', x-52, y, 0, fl=0); s.p('boden', x+62, y+2, 1, fl=1); s.p('hebt', x+10, y-26, 5, prop='brezel')
    s.d('festtafel', 690, 800, 1.6, 0, [None,None,'#cc3333']); s.p('sitzt', 630, 804, 0, fl=0); s.p('sitzt', 750, 804, 4, fl=1); s.p('hebt', 675, 780, 4, prop='krug'); s.p('hebt', 710, 780, 0, prop='krug', fl=1); s.p('haelt', 800, 820, 4, prop='akkordeon', hat='hut'); s.p('hebt', 580, 820, 1, prop='geige'); s.p('tanzt', 840, 830, 1); s.p('tanzt', 870, 832, 0, fl=1)
    s.d('wegweiser', 560, 668, 1.2); s.d('zelt', 1200, 760, 1.4, 0, [None,None,'#ff9900']); s.d('feuer', 1130, 790, 1); s.p('sitzt', 1100, 792, 2, fl=0); s.p('sitzt', 1165, 800, 3, fl=1); s.p('hebt', 240, 700, 6, prop='ballon', fl=0)
    s.p('hebt', 560, 340, 0, prop='fernrohr', fl=1, find='den Mann mit Fernrohr', hat='hut'); s.d('eule', 1250, 440, 1, find='die Eule'); s.d('maus', 1040, 852, 1.2, find='die Maus'); s.d('hase', 30, 850, .9, 0, ['#cc9966'], find='den Hasen'); s.d('kinderwagen', 1240, 690, 1.1, 0, [None,None,'#3399ff'], find='den Kinderwagen'); s.d('oelzweig', 540, 236, 1.1, col=['#ffffff'], z=-300, abs_=1, find='die Taube mit Ölzweig'); s.d('reh', 60, 440, 1.1); s.d('igel', 505, 858, .9, find='den Igel')
    for i in range(16): s.streu(1, lambda x, y: s.d(('laubbaum','tanne','birke')[i%3], x, y, 1.1, 0, [None,None,('#339933','#66cc33')[i%2]]), y0=330, w=26, h=13) if i < 10 else s.d(('laubbaum','tanne')[i%2], (20,130,230,330,960,1060)[i-10], 372, 1.2, 0, [None,None,'#339966'])
    s.leute(36, 'geht winkt steht zeigt rennt hebt geht', ('wanderstab','korb','ballon','fotoapparat','krug'), y0=600); s.dinge(6, 'hund', [['#cc9966'],['#663300'],['#ffffff']], y0=600)
    s.dinge(9, 'busch bluetenbusch', [[None,None,'#339933',None,'#ff99cc'],[None,None,'#66cc33',None,'#ffffff']], y0=420, w=20); s.dinge(56, 'margerite glocke rose', [['#ffffff',None,None,None,'#ffcc00'],['#3366cc',None,None,None,'#ffcc00'],['#ff6666',None,None,None,'#ffff66']], y0=430, w=4, h=3); s.dinge(8, 'falter', [['#ffcc00',None,None,None,'#ff9900']], y0=330, w=5)
    return s

@bild
def pfingsten():
    s = Bild('pfingsten', 'Pfingsten', 'fein', 77, .58, 1.12, 210, flocken=5)
    s.grad(0, 240, '#66aaff', '#fff4cc'); s.grad(240, 880, '#88cc66', '#99dd77')
    s.d('pfingstkirchentaube', 900, 92, 1.75, z=-999, abs_=1, find='die große Taube')
    for x,y,k in ((170,70,1.7),(440,110,1.3),(1180,60,1.5)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#88bb99', [(0,230),(250,180),(520,225),(820,190),(1280,215),(1280,360),(0,360)]); s.flaeche('#99cc66', [(0,290),(400,262),(800,285),(1280,265),(1280,430),(0,430)])
    platz = s.flaeche('#ffeecc', [(330,430),(560,360),(860,370),(1010,450),(960,560),(700,620),(420,570)]); fl = s.flaeche('#66bbee', [(0,640),(200,610),(420,690),(640,740),(900,700),(1130,730),(1280,690),(1280,770),(1130,810),(900,785),(640,820),(420,775),(200,700),(0,730)]); s.flaeche('#99ddff', [(0,662),(200,632),(420,708),(640,757),(900,718),(1130,748),(1280,710),(1280,730),(1130,772),(900,742),(640,780),(420,735),(200,660),(0,690)]); s.sperr.append(fl.buffer(5))
    s.d('kirche', 640, 420, 2.45, col=tag(K1)); [s.d('birke', x, y, 1.35, 0, [None,None,'#66cc33']) for x,y in ((548,428),(632,428),(500,440),(890,440))]
    for i,(n,x,y,c) in enumerate((('haus2',90,350,H2),('haus1',215,345,H1),('haus4',330,335,H5),('haus1',1010,345,H4),('haus2',1130,350,H3),('haus3',1240,350,H1))): s.d(n, x, y, 1.45, i%2, tag(c))
    # Flammen ueber den Koepfen, Menschen aus vielen Laendern
    Hs = [('#ffcc99','kurz'),('#663300','locken'),('#996633','lang'),('#cc9966','kurz'),('#ffcccc','zopf'),('#ffcc99','lang'),('#996633','kurz'),('#cc9966','dutt'),('#663300','kurz'),('#ffcc99','glatze')]
    for i in range(20):
        x = 420+(i%10)*54+(i//10)*22; y = 495+(i//10)*42+abs(4.5-i%10)*-3; h, ha = Hs[(i*3)%10]; s.p(('jubelt','winkt','steht','haelt')[i%4], x, y, i%6, hair=ha, col=[h, '#333333' if h in ('#663300','#996633') else None]); s.d('flamme', x, y-(62 if i%6 not in (2,3) else 50)*s.k(y), 1.2, z=y)
    s.p('hebt', 740, 455, kleid='talar', hair='kurz', hat=None, kind=0, fl=0, col=[None,'#999999'], prop='bibel', k=1.1)
    # Taufe am Fluss
    s.p('hebt', 250, 640, kleid='talar', hair='lang', hat=None, kind=0, prop=None, fl=1, col=[None,'#663300'], find='die Pfarrerin'); s.d('taufbecken', 215, 655, 1.2); s.p('traegt', 180, 650, 1, fl=0); [s.p('steht', 60+i*30, 640+(i%2)*10, i) for i in range(4)]
    s.d('ruderboot', 470, 742, 1.2, 0, [None,None,'#cc3333','#996633']); s.d('ruderboot', 1040, 770, 1.2, 1, [None,None,'#3366cc','#cc3333']); s.d('schwan', 760, 770); s.d('schwan', 820, 752); s.d('ente', 330, 700, 1, 0, ['#996633',None,None,None,'#336633']); s.d('ente', 1210, 750, 1, 1, ['#996633',None,None,None,'#336633']); s.d('segelboot', 640, 790, 1.1, 0, [None,None,'#ff9900','#3366cc'])
    # Pfingstochse, Umzug
    s.d('ochse', 1120, 560, 1.7, 0, find='den Pfingstochsen'); s.p('zieht', 1200, 570, 0, fl=0, hat='hut', kleid='latz'); s.p('jubelt', 1060, 570, 3); s.p('hebt', 1030, 590, 2, prop='maien'); s.p('hebt', 1240, 600, 3, prop='maien', fl=1); s.d('kuh', 1010, 660, 1.2, 0, ['#663300']); s.d('kuh', 920, 640, 1.2, 1, ['#333333'])
    for i,q in enumerate(('posaune','trompete','tuba','posaune','trompete')): s.p('blaest' if q != 'tuba' else 'haelt', 340+i*28, 600+(i%2)*13, (0,1,4)[i%3], fl=0, prop=q)
    s.d('maibaum', 250, 500, 1.35); [s.p('tanzt', 250+math.cos(a)*62, 520+math.sin(a)*20, i, fl=i%2) for i,a in enumerate((0,1,2.1,3.1,4.2,5.2))]
    s.d('windmuehle', 60, 520, 1.3, col=[None,None,None,'#993333',None,'#663300']); s.d('festtafel', 130, 840, 1.7, 0, [None,None,'#3366cc']); s.p('sitzt', 68, 845, 1, fl=0); s.p('sitzt', 194, 845, 0, fl=1); s.d('festtafel', 1130, 860, 1.7, 0, [None,None,'#cc3333']); s.p('sitzt', 1068, 864, 0, fl=0); s.p('sitzt', 1194, 864, 1, fl=1); s.d('picknick', 520, 850, 1.4, 0, [None,None,'#339933']); s.p('boden', 460, 850, 3, fl=0)
    for x,y,c in ((330,180,'#ff6666'),(80,200,'#3399ff'),(1220,190,'#ffcc00')): s.d('flugdrachen', x, y, 1, col=[None,None,c,None,'#ffffff'], z=-300, abs_=1)
    for i in range(9): s.d('taube', 380+i*44+(i%2)*11, 210+(i*37)%70, .9, i%2, ['#ffffff'], z=-200+i, abs_=1)
    s.d('oelzweig', 1090, 215, 1.1, 1, ['#ffffff'], z=-100, abs_=1, find='die Taube mit Ölzweig'); s.d('maus', 830, 850, 1.2, find='die Maus'); s.d('fuchs', 330, 850, .9, find='den Fuchs'); s.d('schnecke', 720, 860, 1, 0, ['#cc9966'], find='die Schnecke'); s.d('windrad', 985, 850, 1.1, find='das Windrad'); s.d('katze', 860, 600, 1, 0, ['#ff9933'], find='die Katze')
    s.dinge(9, 'birke', [[None,None,'#66cc33'],[None,None,'#99cc33']], y0=360, w=20, h=13, k=1.1)
    s.leute(38, 'geht winkt steht zeigt rennt hebt haelt', ('blumen','maien','korb','ballon','maien'), y0=440); s.dinge(8, 'pfingstrose bluetenbusch busch', [[None,None,'#339933',None,'#ff6699']], y0=560, w=16); s.dinge(40, 'pfingstrose margerite glocke', [['#ffffff',None,None,None,'#ffcc00']], y0=420, w=5, h=3)
    return s

@bild
def sommer():
    s = Bild('sommer', 'Sommer', 'bade', 88, .55, 1.12, 200)
    s.grad(0, 190, '#3399ff', '#ccecff'); s.grad(190, 520, '#2288cc', '#66ddee'); s.grad(520, 880, '#ffdd99', '#ffeebb'); s.d('sonne', 200, 66, 1.2, z=-999, abs_=1)
    for x,y,k in ((480,50,1.6),(800,80,1.3),(1130,50,1.5)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#66aa88', [(0,150),(170,120),(330,165),(520,178),(700,150),(960,176),(1130,130),(1280,150),(1280,215),(900,200),(500,206),(0,220)]); see = box(0, 215, 1280, 500)
    s.flaeche('#bbeeff', [(0,492),(180,520),(400,500),(640,530),(880,502),(1100,528),(1280,500),(1280,560),(0,560)]); s.flaeche('#ffeebb', [(0,520),(180,545),(400,524),(640,552),(880,526),(1100,552),(1280,524),(1280,880),(0,880)])
    for i in range(26): x, y = s.R.randrange(1280), s.R.randrange(225, 490); s.flaeche('#aaeeff', [(x,y),(x+14,y-3),(x+30,y),(x+15,y+2)], 0)
    [s.d(n, x, 200, 1.2, 0, tag(c)) for n,x,c in (('haus1',60,H1),('haus4',130,H5),('haus1',1180,H4),('haus4',1250,H2))]; s.d('windmuehle', 1090, 196, 1.2, col=[None,None,None,'#993333',None,'#663300']); [s.d('tanne', x, 196+x%7, 1) for x in range(190,1060,48)]
    [s.d('segelboot', x, y, k, i%2, [None,None,a,b]) for i,(x,y,k,a,b) in enumerate(((180,275,1.3,'#cc3333','#ffffff'),(420,250,1.1,'#3366cc','#663300'),(980,290,1.4,'#ff9900','#cc3333'),(760,245,1,'#339933','#3366cc'),(1190,262,1.1,'#ffcc00','#663333')))]; s.d('schiff', 590, 300, 1.7, 0, [None,None,None,'#3366cc'])
    [s.d('ruderboot', x, y, 1.2, i%2, [None,None,a,b]) for i,(x,y,a,b) in enumerate(((330,350,'#cc3333','#996633'),(840,360,'#339933','#cc3333'),(1160,370,'#ffcc00','#336699')))]
    s.d('steg', 1130, 480, 2); s.p('jubelt', 1070, 474, 2); s.p('sitzt', 1160, 470, 0, prop='angel', fl=0, m='sommer', hat='stroh'); s.p('winkt', 1110, 468, 3)
    for i in range(24): s.streu(1, lambda x, y: s.p('schwimmt', x, y, i%4, extra='reifen' if i%3 == 0 else None), x0=20, x1=1010, y0=330, y1=500, w=17, h=10, sp=0)
    s.streu(3, lambda x, y: s.d('luftmatratze', x, y, 1.05, 0, [None,None,s.R.choice(BUNT)]), y0=360, y1=490, w=30, h=9, sp=0); s.d('ente_gummi', 540, 420, 1.1, find='die Badeente'); s.d('fisch', 60, 420, 1.1, 0, ['#ff9900'], find='den Fisch')
    s.d('bude_eis', 120, 640, 1.5, 0, [None,None,'#ff66cc']); [s.p(p, 200+i*32, 655+(i%2)*6, i, fl=1, prop=q) for i,(p,q) in enumerate((('steht',None),('hebt','eis'),('winkt',None),('hebt','eis'),('jubelt',None)))]
    s.d('bude_obst', 1180, 640, 1.4, 0, [None,None,'#339933']); s.paar(1110, 655)
    for i,(x,y) in enumerate(((430,620),(640,650),(860,630),(1010,720),(300,760),(560,790),(800,770),(130,790),(1200,790))): s.d('schirmliege', x, y, 1.25, i%2, [None,None,BUNT[i],None,BUNT[(i+3)%8]])
    for i,(x,y) in enumerate(((520,690),(740,710),(960,610),(1090,820),(400,860),(690,850))): s.d('handtuch', x, y, 1, i%2, [None,None,BUNT[i],BUNT[i+4]])
    [ (s.d('sandburg', x, y, 1.4), s.p('kniet', x-34, y+4, 2, fl=0), s.p('boden', x+38, y+6, 3, fl=1)) for x,y in ((330,570),(900,830),(720,582))]
    s.p('jubelt', 960, 560, 0); s.p('hebt', 1050, 565, 1, fl=1); s.d('ball', 1005, 520, 1.2, 0, [None,None,'#ff3333',None,'#ffcc00'], z=561)
    s.d('zelt', 60, 730, 1.5, 0, [None,None,'#ff9900']); s.d('kinderwagen', 1250, 700, 1.1, 0, [None,None,'#3366cc'], find='den Kinderwagen'); s.p('hebt', 600, 605, 0, m='sommer', prop='gitarre', kleid='kurz'); s.p('hebt', 480, 560, 1, prop='fotoapparat', m='sommer', find='die Fotografin')
    s.d('huhn', 215, 862, 1, 0, ['#ffffff'], find='das Huhn'); s.d('maus', 1040, 868, 1.2, find='die Maus'); s.d('schnecke', 770, 862, 1, 0, ['#cc6633'], find='die Schnecke'); s.d('hund', 500, 720); s.d('hund', 860, 700, 1, 1, ['#ffffff']); s.d('storch', 1255, 540, 1, 1, find='den Storch')
    [s.d('vogel', x, y, .9, i%2, ['#ffffff',None,None,None,'#cccccc']) for i,(x,y) in enumerate(((300,120),(350,100),(900,130),(1010,110),(660,110)))]
    s.leute(48, 'geht rennt winkt jubelt steht hebt tanzt boden zeigt', ('eis','ballon','eis','korb','schirm'), y0=555, sp=0); s.dinge(8, 'ball eimer', [[None,None,c,None,d] for c,d in (('#ff3333','#ffcc00'),('#3366cc','#ff9900'),('#339933','#ffcc66'))], y0=560); s.dinge(8, 'schilf stein', [['#999999']], y0=545, w=12)
    return s

@bild
def kirchweih():
    s = Bild('kirchweih', 'Kirchweih', 'sommer', 99, .6, 1.12, 230)
    s.grad(0, 250, '#4499ee', '#ddf0ff'); s.grad(250, 880, '#ddcc99', '#ffeecc'); 
    for x,y,k in ((330,60,1.5),(1010,50,1.4)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#88bb77', [(0,235),(300,200),(640,230),(960,200),(1280,230),(1280,330),(0,330)]); s.flaeche('#aacc77', [(0,300),(640,280),(1280,300),(1280,400),(900,440),(300,430),(0,410)])
    for i,(n,x,y,c) in enumerate((('haus2',300,325,H2),('haus1',420,322,H1),('haus4',520,316,H4),('haus1',860,322,H5),('haus2',980,325,H3),('haus3',1090,322,H4))): s.d(n, x, y, 1.45, i%2, tag(c))
    s.d('kirche', 640, 378, 2.4, col=tag(K1)); s.d('wimpel', 620, 260, 1.7, col=[None,None,'#cc3333'], z=379, abs_=1); 
    s.d('riesenrad', 1130, 520, 2.15, col=[None,None,'#cc3333']); s.d('karussell', 190, 560, 2.2, 0, [None,None,'#cc3333']); s.d('festzelt', 180, 350, 1.8, 0, [None,None,'#3366cc',None,'#ffcc00'])
    [s.d('wimpel', x, y, 1.5, col=[None,None,'#3366cc'], z=z) for x,y,z in ((420,400,441),(620,410,442),(820,400,441),(980,415,443))]
    for i,(n,x,y) in enumerate((('bude_kuchen',400,520),('bude_wurst',520,505),('bude_eis',780,505),('bude_los',900,520),('bude_lebkuchen',60,700),('bude_obst',1220,700),('bude_los',70,840))): s.d(n, x, y, 1.4, 0, [None,None,('#cc3333','#3366cc','#ff66cc','#339933','#cc6600')[i%5]])
    # Buehne mit Kapelle, Tanz
    s.d('buehne', 650, 640, 2); [s.p(p, x, 622, v, prop=q, z=641, hat='hut', fl=x > 650) for p,x,v,q in (('haelt',580,0,'akkordeon'),('blaest',615,4,'trompete'),('haelt',650,0,'tuba'),('haelt',690,4,'gitarre'),('hebt',725,0,'geige'))]
    for i in range(7): x = 480+i*58; y = 712+(i%2)*26; s.p('tanzt', x-11, y, (0,4)[i%2], fl=0); s.p('tanzt', x+13, y+1, (1,5)[i%2], fl=1)
    for i,(x,y) in enumerate(((230,740),(330,800),(1010,760),(1110,820),(960,850),(220,860))): s.d('festtafel', x, y, 1.6, 0, [None,None,('#cc3333','#3366cc','#339933')[i%3]]); s.p('sitzt', x-58, y+3, i, fl=0); s.p('sitzt', x+58, y+3, i+1, fl=1); s.p('hebt', x-14, y-20, (0,4,5)[i%3], prop=('krug','wein','brot')[i%3])
    # Festzug
    s.p('geht', 540, 452, kleid='talar', hair='kurz', hat=None, kind=0, fl=1, prop='kreuzstab', col=[None,'#666666'], find='den Pfarrer'); [s.p('geht', 570+i*25, 450+(i%2)*9, i, fl=1, m='fein', prop='fahne' if i%4 == 1 else 'blumen' if i%4 == 3 else None) for i in range(12)]
    s.d('kutsche', 960, 610, 1.3, 1, [None,None,'#339933']); s.d('pferd', 880, 614, 1.15, 1, ['#ffffff','#999999']); s.p('jubelt', 470, 850, 3, fl=0, prop=None); s.d('leiter', 1195, 545, 1)
    s.p('hebt', 760, 840, kleid='streifen', hair='kurz', hat='zylinder', kind=0, prop=None, col=[None,None,'#cc3333','#333333'], find='den Zauberer'); s.d('hase', 790, 850, .9, 0, ['#ffffff'], find='das weiße Kaninchen'); s.d('taube', 740, 790, .8, 0, ['#ffffff'], z=841)
    for i,(x,y) in enumerate(((330,620),(1040,680))): s.p('hebt', x, y, 0, prop='ballon', col=[None,None,None,None,None,('#ff3333','#3399ff')[i]])
    s.d('schwein', 640, 860, 1.1, find='das Glücksschwein'); s.d('maus', 860, 700, 1.2, find='die Maus'); s.d('maibaum', 330, 470, 1.3, find='den Kirmesbaum'); s.d('eule', 1262, 560, .9, find='die Eule'); s.d('windrad', 560, 850, 1.1, find='das Windrad'); s.d('schaukelpferd', 1230, 860, 1, 0, ['#cc9966'], find='das Schaukelpferd')
    s.leute(74, 'geht winkt steht zeigt rennt hebt jubelt traegt hebt', ('ballon','eis','brezel','ballon','krug','blumen','korb'), y0=400); s.dinge(4, 'hund', [['#663300'],['#cc9966'],['#ffffff']], y0=460); s.dinge(8, 'busch', [[None,None,'#339933']], y0=330, y1=440, w=20); s.dinge(5, 'laubbaum', [[None,None,'#339933'],[None,None,'#66cc33']], y0=335, y1=430, w=26)
    return s

@bild
def erntedank():
    s = Bild('erntedank', 'Erntedank', 'herbst', 111, flocken=4)
    s.grad(0, 230, '#66aaee', '#ffeecc'); s.grad(230, 880, '#ccbb55', '#ddcc77'); s.d('sonne', 1100, 74, 1.1, z=-999, abs_=1)
    for x,y,k in ((180,70,1.5),(560,50,1.4),(860,85,1.2)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#99aa66', [(0,205),(240,160),(520,205),(800,165),(1280,200),(1280,330),(0,330)]); s.flaeche('#ffcc44', [(0,262),(260,232),(560,262),(560,330),(0,345)]); s.flaeche('#cc9944', [(560,262),(900,236),(1280,258),(1280,345),(560,330)])
    [s.flaeche('#996633', [(600+i*60,262-i*2),(612+i*60,262-i*2),(560+i*78,335),(540+i*78,335)], 0) for i in range(11)]; s.flaeche('#99bb55', [(0,330),(560,322),(1280,336),(1280,470),(0,470)]); s.flaeche('#ffeebb', [(420,470),(860,470),(1010,640),(980,880),(300,880),(280,640)])
    for i in range(16): s.d('garbe', 24+i*35, 285+(i%3)*18, 1, 0)
    s.d('traktor', 960, 318, 1.6, 0, [None,None,'#cc3333']); s.d('traktor', 330, 372, 1.6, 0, [None,None,'#339933']); s.d('erntewagen', 220, 374, 1.6)
    s.d('scheune', 90, 480, 2, 0, [None,None,None,'#663333']); s.d('kirche', 640, 430, 2, col=tag(K1)); s.d('haus2', 1190, 430, 1.75, 0, tag(H2)); s.d('haus4', 1060, 420, 1.6, 1, tag(H1)); s.d('haus1', 470, 408, 1.4, 0, tag(H5))
    # Altar mit Gaben
    s.d('altar', 640, 580, 2, col=[None,None,'#339933']); s.d('erntekrone', 395, 600, 1.9); [s.d('kuerbis', x, y, 1.2) for x,y in ((540,600),(560,612),(720,608),(745,598),(585,615))]; [s.d('garbe', x, 590, 1.3) for x in (505,775)]; [s.d('gemuese', x, 634, 1.2, 0, [None,None,'#66cc33',None,c]) for x,c in ((560,'#cc3333'),(615,'#ff9900'),(668,'#ffcc00'),(722,'#99cc33'))]; [s.d('sonnenblume', x, y, 1) for x,y in ((480,600),(800,600),(465,612),(815,612))]
    s.p('jubelt', 738, 566, kleid='talar', hair='kurz', hat=None, kind=0, fl=0, col=[None,'#663300'], find='den Pfarrer', z=581); [s.p(('traegt','haelt')[i%2], x, y, i, fl=x > 640, prop=q) for i,(x,y,q) in enumerate(((425,640,'aepfel'),(440,665,'brot'),(475,690,'kuerbis'),(520,712,'aepfel'),(870,640,'kuerbis'),(835,664,'brot'),(800,690,'aepfel'),(755,712,'kuerbis')))]
    for i,q in enumerate(('posaune','trompete','posaune','tuba')): s.p('blaest' if q != 'tuba' else 'haelt', 900+i*27, 570+(i%2)*12, (0,5)[i%2], fl=1, prop=q)
    # Apfelernte
    for x,y in ((70,650),(190,690),(60,800),(1220,560)): s.d('apfelbaum', x, y, 1.5, 0, [None,None,'#669933',None,'#cc3333'])
    s.d('leiter', 110, 660, 1.2); s.p('hebt', 122, 628, 0, z=661, prop=None); s.p('hebt', 230, 700, 1, fl=1); s.p('kniet', 140, 740, 3); [s.d('gemuese', x, y, 1.1, 0, [None,None,'#cc3333',None,'#cc3333']) for x,y in ((160,760),(200,770),(130,820))]
    s.d('bude_obst', 1190, 720, 1.5, 0, [None,None,'#339933']); s.d('bude_kuchen', 1070, 700, 1.4, 0, [None,None,'#cc6600']); s.paar(1130, 740)
    [s.d('kuerbis', 1010+(i*37)%230, 790+(i*23)%80, s.R.uniform(1,1.9)) for i in range(16)]; s.p('bueckt', 1120, 800, 0); s.p('jubelt', 1230, 780, 2); s.d('strohballen', 330, 480, 1.6); s.d('strohballen', 380, 486, 1.6); s.p('jubelt', 350, 452, 2, z=481); s.d('strohballen', 990, 480, 1.5); s.p('sitzt', 985, 462, 3, z=481)
    s.d('festtafel', 640, 800, 1.8, 0, [None,None,'#cc6600']); s.p('sitzt', 572, 806, 0, fl=0); s.p('sitzt', 706, 806, 1, fl=1); s.d('festtafel', 430, 840, 1.7, 0, [None,None,'#cc3333']); s.p('sitzt', 368, 844, 5, fl=0); s.p('sitzt', 494, 844, 4, fl=1); s.d('festtafel', 850, 840, 1.7, 0, [None,None,'#339933']); s.p('sitzt', 788, 844, 1, fl=0); s.p('sitzt', 912, 844, 0, fl=1)
    s.d('vogelscheuche', 850, 352, 1.3, col=[None,None,'#3366cc'], find='die Vogelscheuche'); s.d('igelapfel', 260, 850, .95, find='den Igel mit dem Apfel'); s.d('maus', 940, 720, 1.2, find='die Maus'); s.d('schwein', 255, 560, 1.2, find='das Schwein'); s.d('fuchs', 1250, 640, .8, 1, find='den Fuchs'); s.d('eule', 125, 405, .9, z=482, find='die Eule'); s.d('schnecke', 975, 700, 1, 0, ['#cc3333'], find='die Schnecke')
    [s.d(n, x, y, 1, i%2, [c]) for i,(n,x,y,c) in enumerate((('huhn',170,520,'#ffffff'),('huhn',215,510,'#cc6633'),('hahn',250,500,None),('huhn',300,540,'#ffffff'),('gans',330,570,'#ffffff')))]; s.d('kuh', 1130, 480, 1.1, 0, ['#663300'])
    s.leute(42, 'geht winkt steht traegt hebt bueckt zeigt haelt', ('korb','rechen','blumen','schaufel','korb'), y0=400); s.dinge(6, 'laubbaum', [[None,None,'#cc9900'],[None,None,'#cc6600'],[None,None,'#669933']], y0=360, y1=520, w=26, k=1.15); s.dinge(18, 'sonnenblume garbe', y0=440, w=8); s.dinge(8, 'busch', [[None,None,'#669933']], y0=420, w=20); s.dinge(20, 'margerite blatt', [['#ff9900',None,None,None,'#cc3300'],['#ffcc00',None,None,None,'#996633']], y0=430, w=4, h=3)
    return s

@bild
def herbst():
    s = Bild('herbst', 'Herbst', 'herbst', 122, flocken=3)
    s.grad(0, 220, '#6699cc', '#ffeecc'); s.grad(220, 880, '#bb9944', '#ccaa55')
    for x,y,k in ((240,60,1.7),(640,46,1.4),(1080,80,1.7)): s.d('wolke', x, y, k, col=['#ffffff'], z=-998, abs_=1)
    s.flaeche('#bb7744', [(0,195),(220,150),(500,200),(780,155),(1060,195),(1280,160),(1280,320),(0,320)]); s.flaeche('#ccaa44', [(0,270),(300,240),(640,268),(1000,238),(1280,262),(1280,430),(0,430)]); s.flaeche('#99aa44', [(0,420),(320,380),(620,430),(960,385),(1280,430),(1280,640),(0,620)])
    s.flaeche('#eedd99', [(560,330),(600,330),(640,480),(520,620),(560,760),(520,880),(400,880),(440,760),(420,620),(590,480)]); teich = s.flaeche('#5588aa', [(860,640),(990,600),(1150,615),(1210,680),(1130,740),(950,735)], sperr=5); s.flaeche('#88bbcc', [(880,645),(995,612),(1140,626),(1190,680),(1120,725),(955,722)])
    F = [[None,None,c] for c in ('#cc3300','#ff9900','#ffcc00','#cc6600','#cc9933','#996633')]
    for i in range(24): s.d(('laubbaum','tanne','laubbaum','birke')[i%4], 20+i*54+s.R.randrange(-10,10), 262+s.R.randrange(0,34), 1.25, 0, F[(i*5)%6], z=-300+i)
    s.d('haus4', 330, 372, 1.6, 0, tag(H1)); s.d('haus2', 700, 372, 1.6, 0, tag(H5)); s.d('kirche', 960, 355, 1.35, col=tag(K1)); s.d('haus1', 1150, 368, 1.4, 0, tag(H3))
    [s.d('flugdrachen', x, y, k, i%2, [None,None,a,None,b], z=-100+i, abs_=1) for i,(x,y,k,a,b) in enumerate(((130,130,1.5,'#cc3333','#ffcc00'),(380,90,1.3,'#3366cc','#ffffff'),(560,150,1.1,'#339933','#ffcc00'),(780,95,1.5,'#ff66cc','#ffff66'),(940,150,1.1,'#ff9900','#cc3333'),(1190,110,1.4,'#9966cc','#ffcc00')))]
    [s.p('hebt', x, y, i%4, fl=i%2) for i,(x,y) in enumerate(((170,440),(430,430),(540,420),(820,440),(1010,430),(1230,450)))]
    for x,y in ((230,520),(740,530),(330,800),(1020,830)): s.d('laubhaufen', x, y, 1.9); s.p('jubelt', x-6, y-12, 2, z=y-1); s.p('hebt', x+48, y+4, 0, fl=1, prop='rechen'); s.p('rennt', x-56, y+2, 3, fl=0)
    s.d('feuer', 660, 690, 1.4); [s.p('sitzt' if i%2 else 'kniet', 660+dx, 695+dy, i, fl=dx > 0) for i,(dx,dy) in enumerate(((-46,2),(48,4),(-30,30),(36,32)))]; s.p('steht', 620, 670, 1); s.p('zeigt', 705, 672, 0, fl=1)
    s.d('apfelbaum', 90, 640, 1.5, 0, [None,None,'#cc9900',None,'#cc3333']); s.p('hebt', 130, 652, 1, fl=1); s.d('gemuese', 60, 672, 1.2, 0, [None,None,'#cc3333',None,'#cc3333']); s.d('bank', 280, 640, 1.2, 0, [None,None,'#339966']); s.p('sitzt', 268, 642, 4, dy=2); s.p('sitzt', 292, 642, 0, dy=2, bart=2)
    s.p('geht', 480, 560, 0, prop='schirm', fl=0); s.p('geht', 505, 566, 3, fl=0); s.p('geht', 500, 700, 1, prop='schirm', fl=1); s.d('radler4', 470, 780, 1); s.d('radler5', 600, 450, 1, 1)
    s.d('ente', 960, 680, 1, 0, ['#996633',None,None,None,'#336633']); s.d('ente', 1010, 700, 1, 0, ['#996633',None,None,None,'#336633']); s.d('schwan', 1090, 680); s.p('sitzt', 860, 700, 5, fl=0, prop='angel', find='den Angler'); [s.d('schilf', x, y, 1.2) for x,y in ((850,660),(1210,700),(1160,745),(930,745))]
    [s.d('pilz', 180+(i*41)%210, 720+(i*17)%50, 1.3, 0, [c,None,None,None,e]) for i,(c,e) in enumerate((('#cc3333','#ffffff'),('#996633','#996633'))*6)]; s.p('bueckt', 200, 712, 5); s.p('traegt', 400, 740, 1)
    s.d('hirsch', 1230, 560, 1.2, 1, find='den Hirsch'); s.d('reh', 1150, 545, 1.1); s.d('reh', 1090, 560, 1, 1); s.d('fuchs', 1160, 480, 1, find='den Fuchs'); s.d('igel', 820, 850, 1); s.d('igel', 860, 860, .7); s.d('igel', 780, 866, .7, 1); s.d('igelapfel', 1210, 840, .95, find='den Igel mit dem Apfel'); s.d('eule', 30, 860, 1, find='die Eule'); s.d('maus', 700, 862, 1.2, find='die Maus'); s.d('froschkoenig', 1050, 750, .9, find='den Froschkönig'); s.d('ball', 580, 860, 1, 0, [None,None,'#ff3333',None,'#ffcc00'], find='den Ball'); s.dinge(6, 'eichhorn', y0=420)
    for i in range(15): s.streu(1, lambda x, y: s.d(('laubbaum','birke','laubbaum')[i%3], x, y, 1.2, 0, F[(i*7+2)%6]), y0=390, w=28, h=14)
    s.leute(38, 'geht winkt steht traegt hebt bueckt rennt zeigt', ('korb','rechen','schirm','laterne'), y0=400); s.dinge(8, 'busch', F, y0=420, w=20); s.dinge(6, 'pilz', [['#cc3333',None,None,None,'#ffffff']], y0=600, k=1.2)
    s.dinge(120, 'blatt', [[c] for c in ('#cc3300','#ff9900','#ffcc00','#996633')], y0=380, w=3, h=2, k=1.3)
    return s

@bild
def martinstag():
    s = Bild('martinstag', 'Martinstag', 'winter', 133, .62, 1.12, 240)
    s.grad(0, 250, '#000022', '#443377'); s.grad(250, 880, '#335577', '#447766')
    for i in range(46): s.d('sternchen', s.R.randrange(1280), s.R.randrange(190), s.R.uniform(.6,1.6), z=-900, abs_=1)
    s.d('mond', 210, 80, 1.7, z=-899, abs_=1); s.flaeche('#222244', [(0,215),(210,170),(480,215),(760,170),(1020,215),(1280,175),(1280,330),(0,330)]); s.flaeche('#335566', [(0,275),(400,250),(800,275),(1280,255),(1280,420),(0,420)])
    s.flaeche('#887755', [(0,470),(300,430),(560,480),(820,430),(1090,480),(1280,450),(1280,540),(1080,570),(820,520),(560,570),(300,520),(0,560)]); s.flaeche('#887755', [(1090,500),(1180,560),(1090,700),(800,740),(480,700),(260,740),(0,700),(0,780),(260,820),(480,780),(800,820),(1140,770),(1270,560),(1200,480)])
    for x,y,a,b in ((640,640,190,62),(180,640,120,40)): s.flaeche('#aa8844', [(x+a*math.cos(t),y+b*math.sin(t)) for t in (i*.5236 for i in range(12))]); s.flaeche('#ddaa44', [(x+a*.66*math.cos(t),y+b*.66*math.sin(t)) for t in (i*.5236 for i in range(12))])
    for i,(n,x,y,c,k) in enumerate((('haus2',80,345,H3,1.45),('haus1',210,340,H1,1.45),('haus3',310,335,H4,1.4),('haus2',430,342,H2,1.4),('haus1',900,340,H5,1.45),('haus2',1030,345,H3,1.4),('haus3',1140,340,H1,1.4),('haus4',1235,335,H2,1.45))): s.d(n, x, y, k, i%2, c)
    s.d('kirche', 640, 380, 2.2, col=K1); [s.d('laterne', x, y, 1.15) for x,y in ((150,366),(370,366),(560,410),(960,366),(1190,366),(60,450))]
    s.d('martin', 660, 655, 1.55, 0, ['#ffffff','#cccccc','#999999'], find='Sankt Martin'); s.d('bettlermantel', 760, 665, 1.35, 0, ['#ffcc99','#996633','#996633','#666666'], find='den Bettler', z=666); s.d('feuer', 545, 650, 1.3); s.d('osterfeuer', 180, 660, 1.4)
    L = ('laterne','mondlaterne','sternlaterne'); C = ('#cc3333','#ff9900','#339933','#3366cc','#ff66cc','#ffcc00')
    def zug(pts, n, fl):
        for i in range(n):
            t = i/(n-1)*(len(pts)-1); j = min(int(t), len(pts)-2); u = t-j; x = pts[j][0]*(1-u)+pts[j+1][0]*u; y = pts[j][1]*(1-u)+pts[j+1][1]*u; s.p('hebt' if i%4 else 'geht', x+s.R.uniform(-3,3), y+(i%2)*20-6, i%6, fl=fl, prop=L[i%3] if i%4 else None, col=[None,None,None,None,None,C[i%6]])
    zug([(20,515),(300,478),(560,528),(820,478),(1090,526),(1230,500)], 34, 0); zug([(1160,690),(1060,735),(800,785),(480,745),(260,785),(20,745)], 32, 1)
    for i,q in enumerate(('posaune','trompete','posaune','tuba','trompete')): s.p('blaest' if q != 'tuba' else 'haelt', 380+i*28, 625+(i%2)*13, (0,1,4)[i%3], fl=0, prop=q)
    [s.p(p, x, y, v, fl=x > 640) for p,x,y,v in (('steht',860,640,2),('zeigt',890,655,3),('steht',920,640,1),('jubelt',850,668,2),('betet',950,662,5),('steht',980,645,0))]
    s.d('bude_lebkuchen', 1060, 640, 1.4, 0, [None,None,'#cc3333']); [s.d('martinshorn', 1030+i*18, 612, .9, z=641) for i in range(4)]; s.d('bude_wurst', 60, 650, 1.35, 0, [None,None,'#339933']); s.paar(270, 670); s.paar(110, 672)
    [s.d('gans', x, y, 1, i%2, ['#ffffff']) for i,(x,y) in enumerate(((320,840),(360,855),(400,838),(440,860),(480,842),(290,866)))]; s.p('rennt', 520, 860, 3, fl=1); s.d('gans', 700, 850, 1.1, 0, ['#999999'], find='die graue Gans')
    s.d('igel', 1240, 850, .9, find='den Igel'); s.d('maus', 960, 860, 1.2, find='die Maus'); s.d('eule', 30, 860, 1, find='die Eule'); s.d('katze', 1212, 700, 1.1, 0, ['#333333'], find='die schwarze Katze'); s.d('kuerbis', 830, 860, 1.5, find='den Kürbis')
    for i in range(12): s.streu(1, lambda x, y: s.d(('kahl','tanne','laubbaum')[i%3], x, y, 1.15, 0, [None,None,'#996633']), y0=380, w=26, h=14)
    s.leute(44, 'hebt geht steht winkt hebt zeigt traegt hebt', L+('stern','kerze'), y0=400); s.dinge(6, 'laubhaufen busch', [[None,None,'#336633']], y0=400, w=20); s.dinge(5, 'hund', [['#cc9966'],['#663300']], y0=480); s.dinge(40, 'blatt', [[c] for c in ('#cc6600','#cc9900','#996633')], y0=420, w=3, h=2, k=1.2)
    return s

def himmel(s):
    """Mehr Leben am Himmel: kleine Wolken und Voegel, wo noch Platz ist"""
    R = random.Random(len(s.ob)); nacht = s.name in ('advent','weihnachten','martinstag'); da = [(x, y) for z, nr, x, y, *_ in s.ob if z < -90 or y < 320]
    if nacht: return
    for i in range(16):
        for _ in range(60):
            x, y = R.randrange(30, 1250), R.randrange(24, 135)
            if all(abs(x-a) > 74 or abs(y-b) > 44 for a, b in da) and all(abs(x-a) > 90 for a in {'ostern':[537],'pfingsten':[598],'kirchweih':[600],'winter':[620,380]}.get(s.name, [])):
                da.append((x, y)); s.d('wolke' if i < 5 else 'vogel', x, y, R.uniform(.7,1.1) if i < 5 else R.uniform(.7,1), i%2, ['#ffffff'] if i < 5 else [R.choice(['#663333','#336699','#333333']),None,None,None,'#ffcc99'], z=-997 if i < 5 else -396, abs_=1); break
def alle(namen=None): 
    r = [f() for f in BILDER if not namen or f.__name__ in namen]
    for b in r: himmel(b)
    return r
def symbole():
    fs = [f for _, f in sorted(SYM.values(), key=lambda t: t[0])]; off = []; b = b''
    for f in fs: off.append(4*len(fs)+len(b)); b += f.bytes+(b'\0' if len(f.bytes)&1 else b'')
    return struct.pack('<%dI' % len(off), *off)+b, fs
if __name__ == '__main__':
    bau = Path(__file__).resolve().parent.parent/'bau'; bau.mkdir(exist_ok=True)
    B = alle(sys.argv[1:]); blob, fs = symbole(); (bau/'symbole.bin').write_bytes(blob)
    for b in B: d = b.bytes(); (bau/(b.name+'.bin')).write_bytes(d); print(b.titel, len(b.hg)+len(b.ob), 'Figuren', len(d), 'Bytes, Suche:', len(b.such))
    print(len(fs), 'Symbole', len(blob), 'Bytes')

# ===================== Ausgabe fuer GOC =====================
def oktal(t): return ''.join({'ä':'\\212','ö':'\\232','ü':'\\237','ß':'\\247','Ä':'\\200','Ö':'\\205','Ü':'\\206','"':'\\"'}.get(c, c) for c in t)
def goc():
    B = alle(); _, fs = symbole(); root = Path(__file__).resolve().parent.parent/'Wimmelbildpuzzle'; bl = [bytearray()]; pos = []
    for f in fs:
        b = f.bytes+(b'\0' if len(f.bytes) & 1 else b'')
        if len(bl[-1])+len(b) > 7900: bl.append(bytearray())
        pos.append((len(bl)-1, len(bl[-1]))); bl[-1] += b
    arr = lambda d: ',\n'.join('    '+','.join(map(str, d[i:i+24])) for i in range(0, len(d), 24))
    mx = max(len(b.hg)+len(b.ob) for b in B); ms = max(len(b.such) for b in B)
    o = ['/* Erzeugt von tools/bilder.py - nicht von Hand aendern.\n * Figuren und Bilder; der Aufbau steht in wbmal.goh. */\n\n',
         f'#define NUM_PICS    {len(B)}\n#define NUM_SYMS    {len(fs)}\n#define NUM_BLOCKS  {len(bl)}\n#define MAX_OBJS    {mx+4}         /* so viele Figuren hat ein Bild hoechstens */\n#define MAX_FIND    {ms}          /* gesuchte Figuren je Bild */\n\n']
    for i, b in enumerate(bl): o.append(f'@start Figuren{i}, data;\n@chunk byte SymBlock{i}[] = {{\n{arr(b)}\n}};\n@end Figuren{i};\n\n')
    for i, b in enumerate(B): o.append(f'/* {b.titel.encode("ascii","replace").decode()}: {len(b.hg)+len(b.ob)} Figuren */\n@start Bild{i}, data;\n@chunk byte PicData{i}[] = {{\n{arr(b.bytes())}\n}};\n@end Bild{i};\n\n')
    o.append('/* Namen der Bilder und der gesuchten Figuren, im ResEdit uebersetzbar */\n@start NamenUI, data;\n')
    for i, b in enumerate(B):
        o.append(f'@chunk char StrPic{i}[] = "{oktal(b.titel)}";\n')
        for j, n in enumerate(b.such): o.append(f'@chunk char StrFind{i}_{j}[] = "{oktal(n)}";\n')
    o.append('@end NamenUI;\n\n')
    o.append('static const optr symTab[NUM_BLOCKS] = {\n'+',\n'.join('    '+', '.join(f'@SymBlock{j}' for j in range(i, min(i+5, len(bl)))) for i in range(0, len(bl), 5))+'\n};\n')
    o.append('static const optr picTab[NUM_PICS] = {\n'+',\n'.join('    '+', '.join(f'@PicData{j}' for j in range(i, min(i+5, len(B)))) for i in range(0, len(B), 5))+'\n};\n')
    o.append('static const optr picName[NUM_PICS] = {\n'+',\n'.join('    '+', '.join(f'@StrPic{j}' for j in range(i, min(i+5, len(B)))) for i in range(0, len(B), 5))+'\n};\n')
    o.append('static const byte picFinds[NUM_PICS] = { '+', '.join(str(len(b.such)) for b in B)+' };\n/* was zum Schluss ueber das Bild rieselt: FL_... */\nstatic const byte picFlakes[NUM_PICS] = { '+', '.join(str(b.flocken) for b in B)+' };\n')
    o.append('static const optr findName[NUM_PICS][MAX_FIND] = {\n'+',\n'.join('    { '+', '.join((f'@StrFind{i}_{j}' if j < len(b.such) else 'NullOptr')+('\n     ' if j == 4 else '') for j in range(ms))+' }' for i, b in enumerate(B))+'\n};\n')
    o.append('/* wo Symbol n steht: Block und Abstand darin */\nstatic const byte symBlock[NUM_SYMS] = {\n'+arr([p[0] for p in pos])+'\n};\nstatic const word symPos[NUM_SYMS] = {\n'+arr([p[1] for p in pos])+'\n};\n')
    (root/'wbdaten.goh').write_text(''.join(o), newline='\n')
    gp = root/'wimmel.gp'
    if gp.exists():
        t = gp.read_text(); a, z = t.index('# >>> Bilder'), t.index('# <<< Bilder')
        t = t[:a]+'# >>> Bilder\n'+''.join(f'resource Figuren{i} lmem read-only shared\n' for i in range(len(bl)))+''.join(f'resource Bild{i} lmem read-only shared\n' for i in range(len(B)))+t[z:]; gp.write_text(t, newline='\n')
    print('hoechstens', mx, 'Figuren je Bild;', len(bl), 'Bloecke')
if __name__ == '__main__' and len(sys.argv) == 1: goc()
