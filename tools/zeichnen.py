"""Grundlagen fuer die Figuren: Formen sammeln, Umriss bilden, als Bytes ablegen.
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
import math, struct
from shapely.geometry import Polygon, LineString, Point, MultiPolygon
from shapely.ops import unary_union

INK = '#331a1a'                                   # Farbe der Umrisse
LV = [0, 51, 102, 153, 204, 255]

def pal(c):
    """#rrggbb -> Nummer der GEOS-Palette; 1..6 und 9..14 sind Farbplaetze"""
    if isinstance(c, int): return c
    r, g, b = (int(c[i:i+2], 16) for i in (1, 3, 5))
    best = min(((abs(r-R)**2*3+abs(g-G)**2*4+abs(b-B)**2*2, 40+36*i+6*j+k)
                for i, R in enumerate(LV) for j, G in enumerate(LV) for k, B in enumerate(LV)))
    if max(r, g, b)-min(r, g, b) < 14:            # Grautoene 16..31
        best = min(best, min(((abs(r-v*17)**2*9, 16+v) for v in range(16))))
    return best[1]

def polys(g):
    if g.is_empty: return []
    if isinstance(g, Polygon): return [g]
    return [p for p in getattr(g, 'geoms', []) if isinstance(p, Polygon)]

class Fig:
    """Eine Figur; Fusspunkt ist (0,0), y zeigt nach unten, Einheit: Punkte bei 1280 x 880"""
    def __init__(s): s.sh = []; s.sil = []; s.out = .9
    # ---- Formen; o=False: zaehlt nicht zum Umriss
    def poly(s, c, *pts, o=True):
        pts = [tuple(p) for p in pts]; s.sh.append((c, [pts]))
        if o: s.sil.append(Polygon(pts).buffer(0))
        return s
    def geo(s, c, g, o=True, tol=.12):
        for p in polys(g):
            q = p.simplify(tol)
            if q.is_empty or not isinstance(q, Polygon): continue
            s.sh.append((c, [list(q.exterior.coords)[:-1]]+[list(i.coords)[:-1] for i in q.interiors if Polygon(i).area > .8]))
        if o: s.sil.append(g)
        return s
    def ell(s, c, x, y, rx, ry=None, o=True):
        ry = rx if ry is None else ry; s.sh.append((c, (x, y, rx, ry)))
        if o: s.sil.append(Polygon([(x+rx*math.cos(a*math.pi/8), y+ry*math.sin(a*math.pi/8)) for a in range(16)]))
        return s
    def line(s, c, w, *pts, o=True, cap=1):       # Linie mit runden Enden
        return s.geo(c, LineString(pts).buffer(w/2, quad_segs=2, cap_style=cap, join_style=1), o)
    def thin(s, w, *pts, c=INK): return s.line(c, w, *pts, o=False)
    def rect(s, c, l, t, r, b, o=True): return s.poly(c, (l, t), (r, t), (r, b), (l, b), o=o)
    def rnd(s, c, l, t, r, b, q, o=True):
        from shapely.geometry import box
        return s.geo(c, box(l+q, t+q, r-q, b-q).buffer(q, quad_segs=3), o)
    def rot(s, c, x, y, rx, ry, deg, o=True):     # gedrehte Ellipse
        a = math.radians(deg); n = 12
        return s.poly(c, *[(x+rx*math.cos(t)*math.cos(a)-ry*math.sin(t)*math.sin(a), y+rx*math.cos(t)*math.sin(a)+ry*math.sin(t)*math.cos(a))
                           for t in (i*2*math.pi/n for i in range(n))], o=o)
    def star(s, c, x, y, r, q, n=5, deg=-90, o=True):
        return s.poly(c, *[(x+(r if i % 2 == 0 else q)*math.cos(math.radians(deg+180*i/n)), y+(r if i % 2 == 0 else q)*math.sin(math.radians(deg+180*i/n)))
                           for i in range(2*n)], o=o)
    def blob(s, c, x, y, rx, ry, n=9, d=.16, seed=1, o=True):   # Wolke, Laub
        import random; R = random.Random(seed); g = []
        for i in range(n):
            a = 2*math.pi*i/n+R.uniform(-.1, .1); k = 1+R.uniform(-d, d)
            g.append(Point(x+rx*.62*math.cos(a)*k, y+ry*.62*math.sin(a)*k).buffer(1, quad_segs=2))
        from shapely import affinity
        g = [affinity.scale(p, rx*.46, ry*.46) for p in g]+[affinity.scale(Point(x, y).buffer(1, quad_segs=4), rx*.7, ry*.7)]
        return s.geo(c, unary_union(g), o, tol=.35)
    def add(s, f, dx=0, dy=0, k=1, fl=1):         # andere Figur einsetzen
        from shapely import affinity
        T = lambda p: (p[0]*k*fl+dx, p[1]*k+dy)
        for c, d in f.sh:
            s.sh.append((c, [[T(p) for p in q] for q in d]) if isinstance(d, list) else (c, (*T(d[:2]), d[2]*k, d[3]*k)))
        s.sil += [affinity.affine_transform(g, [k*fl, 0, 0, k, dx, dy]) for g in f.sil]
        return s
    # ---- Ausgabe
    def data(s, sub=lambda c: c):
        sh = [(sub(c), d) for c, d in s.sh]
        if s.out and s.sil:
            u = unary_union([g.buffer(s.out, quad_segs=2) for g in s.sil if not g.is_empty])
            f = Fig(); f.geo(INK, u, o=False, tol=.22); sh = f.sh+sh
        xs, ys = [], []
        for c, d in sh:
            if isinstance(d, tuple): xs += [d[0]-d[2], d[0]+d[2]]; ys += [d[1]-d[3], d[1]+d[3]]
            else:
                for q in d: xs += [p[0] for p in q]; ys += [p[1] for p in q]
        cx, cy = (min(xs)+max(xs))/2, (min(ys)+max(ys))/2; hw, hh = (max(xs)-min(xs))/2, (max(ys)-min(ys))/2
        unit = max(hw, hh)/126
        s.box = (min(xs), min(ys), max(xs), max(ys))
        cx, cy = round(cx*8)/8, round(cy*8)/8
        q8 = lambda v: max(-127, min(127, round(v/unit))) & 255
        out = bytearray(struct.pack('<HhhBB', max(1, round(unit*1024)), int(cx*8), int(cy*8), min(127, math.ceil(hw/unit)+1), min(127, math.ceil(hh/unit)+1)))
        for c, d in sh:
            c = pal(c)
            if isinstance(d, tuple):
                out += bytes([1, c, q8(d[0]-cx), q8(d[1]-cy), max(1, round(d[2]/unit)), max(1, round(d[3]/unit))])
                continue
            cs = []
            for q in d:                           # doppelte Punkte weglassen
                z = []
                for p in q:
                    v = (q8(p[0]-cx), q8(p[1]-cy))
                    if not z or z[-1] != v: z.append(v)
                if len(z) > 1 and z[0] == z[-1]: z.pop()
                if len(z) > 2: cs.append(z[:255])
            if not cs: continue
            out += bytes([2, c]) if len(cs) == 1 else bytes([3, c, len(cs)])
            for z in cs: out += bytes([len(z)])+b''.join(bytes(p) for p in z)
        return bytes(out+b'\0')
