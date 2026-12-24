"""Tiere, Pflanzen, Haeuser, Fahrzeuge und alles, was zu den Festen gehoert.
Farben 1..6 sind Plaetze, die das Bild je Figur fuellt; 9..14 dieselben dunkler.
Copyright 2026 Johannes Moeller, Syhra - Apache License 2.0"""
from zeichnen import *
from leute import mensch, ding
from shapely.geometry import box
from shapely import affinity
WH, BK, BR, DB, GN, DG, YE, RD, GY, LG = '#ffffff','#333333','#996633','#663300','#66cc33','#339933','#ffcc00','#cc3333','#999999','#cccccc'
D = {}
def ding_(fn): D[fn.__name__.strip('_')] = fn; return fn
def eye(f, x, y, r=.9): f.ell(BK, x, y, r, o=False)

# ===================== Tiere (schauen nach rechts) =====================
def vier(c, L, H, leg, neck, head, tail=None, dark=None, lw=2.6, belly=0):
    """Vierbeiner: Rumpf L x H auf Beinen leg; neck = (dx,dy) des Kopfes, head = (rx,ry)"""
    f = Fig(); y = -leg-H/2; dk = dark or c
    for x in (-L*.32, L*.38): f.line(dk, lw, (x,y),(x+1,-.6))
    if tail: f.line(tail[0], tail[1], (-L*.45,y-H*.2), *[(-L*.45+a,y+b) for a,b in tail[2:]])
    f.line(c, H*.62, (L*.32,y-H*.05),(L*.4+neck[0]*.75,y+neck[1]*.75))
    f.ell(c, 0, y, L/2, H/2)
    for x in (-L*.4, L*.27): f.line(c, lw+.6, (x,y+H*.1),(x,-.6))
    hx, hy = L*.4+neck[0], y+neck[1]; f.ell(c, hx, hy, *head); f.hx, f.hy = hx, hy
    return f
@ding_
def hund():
    f = vier(1, 21, 9, 6, (4,-9), (5,4.4), (1,2.4,(-5,-7)), 9); x, y = f.hx, f.hy
    f.ell(1, x+4.5, y+1.4, 3, 2.2); f.ell(BK, x+7, y+.6, 1.2, o=False); f.rot(9, x-3, y+1.5, 1.9, 4.4, 15); eye(f, x+1.6, y-1); f.line(RD, 1.5, (x-3,y+5),(x+1,y+5.4), o=False); return f
@ding_
def katze():
    f = Fig(); f.line(1, 2.4, (-6,-4),(-11,-7),(-10,-15)); f.ell(1, 0, -7, 6.6, 7); f.ell(1, 2, -17, 5.6, 5); f.poly(1,(-3,-19),(-3,-25),(1,-21.5)); f.poly(1,(7,-19),(7,-25),(3,-21.5))
    f.ell(WH, 2, -6, 3, 4, o=False); eye(f, 0, -17.4); eye(f, 4.6, -17.4); f.ell('#ff9999', 2.3, -15.4, .9, .7, o=False); [f.thin(.8, (-6+i*3,-9+i*.3),(-5+i*3,-12), c=9) for i in range(2)]; f.ell(1, 4, -1.6, 3, 1.9); return f
def _schaf(k=1):
    f = Fig(); [f.line(BK, 2.6*k, (x*k,-9*k),(x*k,-.8)) for x in (-7,-3,5,8)]
    f.blob(WH, 0, -14*k, 14*k, 9.5*k, 10, .1, 3); f.thin(.8, (-6*k,-15*k),(-4*k,-13*k),(-2*k,-15*k), c=LG); f.thin(.8, (1*k,-11*k),(3*k,-9.4*k),(5*k,-11*k), c=LG)
    f.ell('#ffcc99' if k < 1 else BK, 14*k, -18*k, 4.4*k, 5*k); f.ell(WH, 12.5*k, -22*k, 4*k, 2.8*k); f.rot(BK, 10*k, -18.5*k, 1.5*k, 3.4*k, 50); eye(f, 15.4*k, -19*k, .9) if k < 1 else f.ell(WH, 15.4*k, -19*k, .9, o=False); return f
@ding_
def schaf(): return _schaf()
@ding_
def lamm(): return _schaf(.62)
@ding_
def kuh():
    f = vier(WH, 40, 19, 12, (6,-7), (7,6), (BK,1.4,(-4,6),(-4,16)), LG, 4.4); x, y = f.hx, f.hy
    f.geo(1, Point(-9,-25).buffer(6).intersection(box(-40,-31,40,-10)), o=False); f.geo(1, Point(5,-20).buffer(5.4), o=False); f.ell('#ff9999', -6, -11.6, 4, 2.6); f.ell('#ff9999', x+4.4, y+2.4, 4, 3.6); f.ell(1, x-4, y-2, 3, 4, o=False); eye(f, x+1, y-1.6, 1.1)
    f.line('#ffcc99', 1.8, (x-3,y-5),(x-4,y-9)); f.line('#ffcc99', 1.8, (x+2,y-5.4),(x+3,y-9.4)); f.ell(YE, x-6, y+9, 2.4, 2.8); eye(f, x+5, y+2, .7); return f
@ding_
def pferd():
    f = Fig(); [f.line(9, 4, (x,-20),(x+q,-10),(x+q-1,-1)) for x,q in ((-13,-2),(11,3))]; f.line(2, 4.4, (-19,-28),(-26,-20),(-25,-10))
    f.ell(1, 0, -26, 20, 9.5); f.poly(1, (8,-32),(20,-52),(27,-48),(20,-22)); f.rot(1, 28, -48, 9.5, 4.8, 32); f.poly(1,(21,-53),(22,-59),(26,-53)); [f.line(1, 4.6, (x,-20),(x-1,-10),(x-1,-1)) for x in (-15,14)]
    f.line(2, 4, (20,-54),(14,-44),(9,-34)); eye(f, 28, -50, 1.2); [f.rect(BK, x-3.4, -3, x+1.6, 0) for x in (-15,14)]; f.thin(1, (33,-41),(27,-45),(24,-50)); return f
@ding_
def ochse():
    f = vier(BR, 44, 21, 12, (7,-4), (8,7), (DB,1.6,(-4,6),(-4,17)), DB, 5); x, y = f.hx, f.hy
    f.ell('#ffcc99', x+5, y+3, 4.4, 4); eye(f, x+1, y-2, 1.2); eye(f, x+6, y+2, .8); f.line(LG, 2.2, (x-3,y-6),(x-7,y-11),(x-5,y-14)); f.line(LG, 2.2, (x+3,y-6),(x+7,y-11),(x+6,y-14))
    cs = ('#ff3333',YE,'#ff66cc',WH,'#3399ff')
    for i in range(9): f.ell('#339933', -14+i*3.4+2, -31.5-abs(i-4)*.1, 2.6, 1.8); 
    for i in range(10): f.ell(cs[i%5], -15+i*3.4, -32.4, 2.3)
    for i in range(6): f.ell(cs[(i+2)%5], x-6+i*2.3, y-7-math.sin(i*.63)*4, 2.4)
    f.line(YE, 2, (x-9,y+4),(x-5,y+11),(x-1,y+7), o=False); f.ell(YE, x-4, y+13, 3, 3.6); return f
@ding_
def schwein():
    f = vier('#ff9999', 26, 14, 5, (4,-2), (6.5,6), ('#ff9999',1.4,(-4,-3),(-2,-6),(-5,-7)), '#cc6666', 3.4); x, y = f.hx, f.hy; f.ell('#ff6666', x+5.4, y+1, 2.6, 3); f.poly('#ff6666',(x-4,y-4),(x-2,y-10),(x+1,y-5)); eye(f, x+1, y-1.6); return f
@ding_
def esel():
    f = vier(GY, 30, 14, 12, (6,-13), (5,4.4), (BK,1.4,(-3,5),(-3,11)), '#666666', 3.4); x, y = f.hx, f.hy; f.rot(LG, x+5, y+2.4, 4.6, 3.2, 30); [f.rot(GY, x-3+q*4, y-7, 1.9, 5.5, -12+q*20) for q in (0,1)]; eye(f, x+1, y-1); f.line(BK, 1.8, (x-5,y-3),(x-9,y+6), o=False); return f
@ding_
def reh():
    f = vier('#cc9966', 24, 10, 13, (6,-13), (4.4,3.8), (WH,3,(-2,-2)), BR, 2); x, y = f.hx, f.hy; f.ell('#cc9966', x+4, y+1, 3, 2.2); eye(f, x+1, y-.8); f.rot('#cc9966', x-3, y-4, 1.6, 4, -35); f.ell(BK, x+6.6, y+.4, 1, o=False); [f.ell(WH, -5+i*4, -20-i%2*2, 1, o=False) for i in range(4)]; return f
@ding_
def hirsch():
    f = vier(BR, 34, 15, 17, (7,-18), (5.4,4.6), (WH,3.4,(-3,0)), DB, 3); x, y = f.hx, f.hy; f.ell(BR, x+5, y+1.6, 3.6, 2.6); eye(f, x+1, y-1); f.ell(BK, x+8.2, y+.8, 1.1, o=False)
    for q in (-1,1): f.line('#cc9966', 1.7, (x,y-4),(x+q*7,y-13),(x+q*6,y-23)); f.line('#cc9966', 1.6, (x+q*7,y-13),(x+q*13,y-18)); f.line('#cc9966', 1.6, (x+q*4,y-9),(x+q*10,y-10))
    f.poly('#cc9966', (8,-22),(14,-30),(18,-20), o=False); return f
@ding_
def fuchs():
    f = vier('#ff6600', 22, 8.5, 6, (4,-6), (5,4), ('#ff6600',6,(-9,2),(-14,-1)), DB, 2.4); x, y = f.hx, f.hy; f.ell(WH, -25, -12, 3, 2.6); f.poly('#ff6600',(x+1,y-3.4),(x+11,y+2),(x+1,y+3.6)); f.poly(WH,(x+1,y+1),(x+10,y+2),(x+1,y+3.8),o=False); [f.poly('#ff6600',(x-4+q,y-2),(x-3+q,y-8.4),(x+q,y-3)) for q in (0,4)]; eye(f, x+2, y-.6); eye(f, x+10.6, y+1.7); return f
@ding_
def hase():                                       # sitzt
    f = Fig(); f.ell(1, -2, -7, 7.4, 7); f.ell(WH, -9, -4, 2.6); f.ell(1, 4, -15, 5.2, 4.8); f.rot(1, 1.5, -24, 1.9, 6.4, -14); f.rot(1, 5, -24.4, 1.9, 6.4, 6); f.rot('#ff9999', 5, -24, .9, 4.4, 6, o=False)
    eye(f, 6, -15.6); f.ell('#ff9999', 9, -14, 1, .8, o=False); f.ell(9, -3, -5, 4.4, 4.4, o=False); f.ell(1, 4, -1.7, 4, 2); return f
@ding_
def osterhase():                                  # mit Kiepe voller Eier
    f = Fig(); f.poly('#cc9966', (-16,-31),(-5,-31),(-6,-13),(-14,-13)); [f.thin(.8, (-16,-27+i*5),(-5,-27+i*5), c=BR) for i in range(3)]
    for i,c in enumerate(('#ff6666','#66ccff',YE,'#99cc33')): f.ell(c, -14+i*2.8, -32-(i%2)*2, 2, 2.6)
    f.line(1, 5, (-3,-13),(-5,-6),(-6,-2)); f.line(1, 5, (3,-13),(5,-6),(5,-2)); f.ell(1, -4, -2, 5, 2.4); f.ell(1, 7, -2, 5, 2.4); f.rnd(1, -7, -32, 7, -11, 5); f.geo(3, box(-7.4,-31,7.4,-17).buffer(1)); f.poly(WH,(-3,-32),(3,-32),(0,-25),o=False); f.rect(YE,-1,-24,1,-22,o=False)
    f.line(1, 4, (6,-28),(12,-22),(17,-26)); f.ell(1, 1, -39, 7.4, 6.8); f.rot(1, -3, -52, 2.6, 8.6, -12); f.rot(1, 4, -52, 2.6, 8.6, 8); f.rot('#ff9999', 4, -52, 1.2, 6, 8, o=False); f.rot('#ff9999', -3, -52, 1.2, 6, -12, o=False)
    f.ell(WH, 3, -36, 4.6, 3.2, o=False); eye(f, -.6, -40.6, 1.1); eye(f, 5, -40.6, 1.1); f.ell('#ff6666', 3, -37.6, 1.3, 1, o=False); f.rect(WH, 2, -35, 4, -32.6, o=False); ding(f, 'pinsel', 17, -27); return f
@ding_
def igel():
    f = Fig(); f.poly(DB, *[(math.cos(math.radians(a))*(11 if i%2 else 8.6)-1, math.sin(math.radians(a))*(9.4 if i%2 else 7.4)-2.6) for i,a in enumerate(range(180,361,12))]); f.poly('#ffcc99', (6,-8),(14,-2.6),(6,-1)); f.ell(BK, 14, -2.8, 1.2); eye(f, 8.6, -4.8); [f.ell('#ffcc99', x, -.8, 1.8, 1.1) for x in (-6,4)]; [f.thin(.6, (-7+i*3,-5-i%2*2),(-8+i*3,-7.4-i%2*2), c='#cc9966') for i in range(5)]; return f
@ding_
def igelapfel(): f = D['igel'](); f.ell(RD, -2, -13, 3.4); f.line(DG, 1, (-2,-16),(-.6,-18)); return f
@ding_
def eichhorn():
    f = Fig(); f.line('#cc6600', 6, (-5,-3),(-10,-9),(-9,-17),(-5,-19)); f.ell('#cc6600', 0, -7, 5, 6.4); f.ell(WH, 2, -6, 2.6, 4, o=False); f.ell('#cc6600', 3, -15, 4.4, 4); f.poly('#cc6600',(0,-17),(.4,-22),(3,-18.4)); eye(f, 4.6, -15.4); f.ell(DB, 6, -9, 2, 2.3); f.ell('#cc6600', 2, -1.4, 4, 1.7); return f
@ding_
def maus(): f = Fig(); f.line('#ff9999', 1, (-5,-2),(-10,-1),(-13,-4)); f.ell(GY, 0, -3.4, 6, 3.6); f.ell(GY, 5, -4, 3.4, 2.8); f.ell('#ff9999', 3, -7.4, 2, 2.2); eye(f, 6.4, -4.6, .7); f.ell(BK, 8.6, -3.6, .8); return f
@ding_
def huhn():
    f = Fig(); f.line(YE, 1.3, (-1,-5),(-1,0),(2,0)); f.line(YE, 1.3, (2,-5),(2,0),(5,0)); f.geo(1, Polygon([(-12,-16),(-6,-13),(3,-13),(7,-20),(9,-14),(6,-5),(-4,-4),(-10,-9)]).buffer(1.4)); f.ell(1, 8, -19, 3.6); f.poly(YE,(11,-20),(14.6,-18.6),(11,-17.4)); f.ell(RD, 7.4, -23.4, 2.4, 1.7); f.ell(RD, 10, -15.4, 1.2, 1.8); eye(f, 9, -19.6, .8); f.ell(9, -2, -9.6, 4.4, 3, o=False); return f
@ding_
def hahn():
    f = Fig(); f.line(YE, 1.5, (-1,-6),(-1,0),(3,0)); [f.line(c, 3, (-7,-14),(-13,-22+i*4),(-15,-15+i*4)) for i,c in enumerate(('#006633','#339966','#003366'))]; f.geo('#cc6600', Polygon([(-9,-16),(2,-16),(7,-26),(10,-18),(7,-7),(-4,-5)]).buffer(1.4)); f.ell('#ff9933', 9, -26, 4); f.poly(YE,(12,-27),(16,-25),(12,-24)); f.poly(RD,(5,-29),(5,-34),(8,-31),(9,-35),(11,-31),(13,-33),(12,-29)); f.ell(RD, 11.6, -21.4, 1.6, 2.4); eye(f, 10, -26.6); f.ell('#006633', -1, -11.6, 4.6, 3, o=False); return f
@ding_
def kueken(): f = Fig(); f.line('#ff6600', 1, (0,-3),(0,0),(2,0)); f.ell('#ffff33', 0, -5, 4.4, 3.8); f.ell('#ffff33', 3, -9.4, 3); f.poly('#ff6600',(5.6,-10),(8.4,-9),(5.6,-8)); eye(f, 4, -10, .7); return f
@ding_
def gans():
    f = Fig(); f.line('#ff6600', 1.6, (0,-6),(0,-.6),(4,-.6)); f.line('#ff6600', 1.6, (-4,-6),(-4,-.6),(0,-.6)); f.geo(1, Polygon([(-16,-16),(-6,-15),(5,-15),(8,-10),(3,-5),(-7,-5)]).buffer(1.6)); f.line(1, 4.4, (5,-12),(9,-20),(8,-29)); f.ell(1, 9.6, -30, 4, 3.4); f.poly('#ff6600',(12.6,-31.6),(18,-29),(12.6,-28)); eye(f, 10.6, -31, .8); f.thin(1, (-9,-13),(-3,-9),(2,-12), c=LG); return f
@ding_
def ente(): f = Fig(); f.geo(1, Polygon([(-11,-9),(5,-8),(7,-4),(3,0),(-6,0)]).buffer(1.4)); f.line(1, 3.4, (5,-6),(6,-11)); f.ell(5, 7, -12.4, 3.6, 3.3); f.poly('#ff9900',(10,-13.4),(14.4,-11.6),(10,-10.6)); eye(f, 8, -13.2, .7); f.ell(9, -2, -4, 4.6, 2.4, o=False); return f
@ding_
def schwan(): f = Fig(); f.geo(WH, Polygon([(-15,-14),(-4,-11),(6,-9),(9,-4),(5,0),(-8,0)]).buffer(1.4)); f.line(WH, 3, (7,-5),(12,-13),(7,-21),(10,-25)); f.ell(WH, 11, -25.4, 3.2, 2.6); f.poly('#ff6600',(13.6,-26.4),(18,-23.6),(13.6,-24)); eye(f, 12, -26, .7); f.thin(1, (-9,-9),(-2,-5),(4,-6), c=LG); return f
@ding_
def storch():
    f = Fig(); f.line('#ff3300', 1.4, (0,-18),(0,0),(4,0)); f.line('#ff3300', 1.4, (-2,-18),(4,-10),(1,-6)); f.geo(WH, Polygon([(-10,-26),(4,-28),(7,-22),(2,-17),(-7,-19)]).buffer(1.4)); f.geo(BK, Polygon([(-15,-25),(-4,-24),(-2,-20),(-10,-20)]).buffer(1)); f.line(WH, 3.2, (6,-25),(9,-34),(8,-38)); f.ell(WH, 9, -40, 3.6, 3.2); f.poly('#ff3300',(12,-41.6),(24,-37),(12,-38.6)); eye(f, 10, -40.6, .9); return f
@ding_
def nest(): f = Fig(); [f.line(c, 1.5, (-16+i*2.2,-1-(i%3)*2),(-7+i*2.2,-5+(i%4)*1.4)) for i,c in enumerate((BR,DB)*5)]; f.ell(BR, 0, -3, 15, 4); g = D['storch'](); f.add(g, -2, 2, .8); return f
@ding_
def taube(): f = Fig(); f.geo(1, Polygon([(-13,-5),(-2,-7),(6,-9),(5,-3),(-3,-2)]).buffer(1.2)); f.ell(1, 7, -9.4, 2.9); f.poly('#ff9900',(9.6,-10),(12.6,-8.8),(9.6,-8)); f.poly(1,(-4,-6),(-12,-19),(-1,-15),(3,-7)); f.thin(.8, (-7,-14),(-1,-8), c=LG); eye(f, 7.8, -10, .7); return f
@ding_
def oelzweig(): f = D['taube'](); f.line(DG, 1, (12,-9),(19,-6)); [f.rot(DG, 14+i*2, -9+i*1.4+(i%2)*3, 1, 2.4, 30) for i in range(4)]; return f
@ding_
def vogel(): f = Fig(); f.line(BK, .8, (0,-3),(0,0)); f.poly(9,(-4,-7),(-11,-10),(-10,-6)); f.ell(1, 0, -6, 5.4, 4); f.ell(1, 4, -10, 3.2); f.ell(5, 2, -5, 3, 2.6, o=False); f.poly(YE,(7,-10.6),(10,-9.6),(7,-8.8)); eye(f, 5, -10.6, .7); return f
@ding_
def eule(): f = Fig(); f.ell(BR, 0, -9, 7, 9); f.poly(BR,(-6,-15),(-6.4,-21),(-1,-17)); f.poly(BR,(6,-15),(6.4,-21),(1,-17)); [f.ell(WH, q*2.9, -12.4, 2.8, o=False) for q in (-1,1)]; [eye(f, q*2.7, -12.4, 1.2) for q in (-1,1)]; f.poly(YE,(-1,-11),(1,-11),(0,-8),o=False); [f.thin(.8, (-3+i*2.4,-5),(-2+i*2.4,-3.6),(-1+i*2.4,-5), c='#ffcc99') for i in range(3)]; return f
@ding_
def frosch(): f = Fig(); f.ell(DG, -6, -2.6, 3.6, 2.6); f.ell(DG, 6, -2.6, 3.6, 2.6); f.ell(GN, 0, -5, 7, 5); [f.ell(GN, q*3.4, -10, 2.4) for q in (-1,1)]; [f.ell(WH, q*3.4, -10.2, 1.5, o=False) for q in (-1,1)]; [eye(f, q*3.4, -10, .8) for q in (-1,1)]; f.thin(.8, (-4,-5),(0,-3.4),(4,-5)); return f
@ding_
def froschkoenig(): f = D['frosch'](); f.poly(YE,(-3.4,-11.6),(-4.4,-17),(-1.6,-14.4),(0,-18),(1.6,-14.4),(4.4,-17),(3.4,-11.6)); return f
@ding_
def falter(): f = Fig(); f.out=.6; f.rot(1, -3.4, -5, 3, 4.2, -35); f.rot(1, 3.4, -5, 3, 4.2, 35); f.ell(5, -2.4, -1.6, 2, 2.2); f.ell(5, 2.4, -1.6, 2, 2.2); f.line(BK, 1.1, (0,-6),(0,0)); return f
@ding_
def biene(): f = Fig(); f.out=.6; f.ell(WH, -1, -5, 2.4, 2); f.ell(WH, 2, -5, 2.2, 1.9); f.ell(YE, 0, -2, 4, 2.4); f.rect(BK, -1, -4.2, .2, .2, o=False); f.rect(BK, 1.6, -4, 2.6, 0, o=False); return f
@ding_
def marienkaefer(): f = Fig(); f.ell(BK, 5, -3.4, 2.4); f.geo(RD, Point(0,-3).buffer(5).intersection(box(-9,-9,9,-.6))); [f.ell(BK, x, y, 1, o=False) for x,y in ((-2,-3),(1,-5.4),(2,-2.4))]; return f
@ding_
def schnecke(): f = Fig(); f.line('#ffcc99', 3, (-7,-1.5),(6,-1.5),(9,-5)); f.line('#ffcc99', .9, (9,-5),(10,-9)); f.line('#ffcc99', .9, (9,-5),(12.4,-8)); f.ell(1, -1, -6, 5.4); f.ell(9, -1, -6, 3.2, o=False); f.ell(1, -.6, -6, 1.6, o=False); return f
@ding_
def fisch(): f = Fig(); f.poly(1,(-5,-4),(-11,-8),(-11,0)); f.ell(1, 0, -4, 7, 3.8); eye(f, 4, -5, .9); f.thin(.8, (1.6,-7),(.6,-4),(1.6,-1), c=9); return f
@ding_
def ente_gummi(): f = Fig(); f.geo('#ffff00', Polygon([(-9,-7),(4,-6),(5,-3),(2,0),(-5,0)]).buffer(1.4)); f.ell('#ffff00', 4, -10, 4); f.poly('#ff3300',(7.4,-11),(11.6,-9.6),(7.4,-8)); eye(f, 5, -11); f.poly('#cc0000', (-1,-13),(1,-18),(7,-18),(8,-13)); return f

# ===================== Pflanzen =====================
def _tanne(schnee=0, licht=0, h=70, w=25):
    f = Fig(); f.rect(DB, -3.4, -10, 3.4, 0); n = 4; g = '#006633'; step = (h-12)/n
    for i in range(n):
        y = -8-i*step*.92; r = w*(1-i*.21); f.poly(g if i%2 else '#339966', (-r,y),(-r*.55,y+2),(0,y+.6),(r*.55,y+2),(r,y),(r*.28,y-step*1.25),(0,y-step*1.5),(-r*.28,y-step*1.25))
        if schnee: f.poly(WH, (-r*.66,y-step*.42),(-r*.3,y-step*.24),(0,y-step*.5),(r*.36,y-step*.2),(r*.6,y-step*.5),(r*.26,y-step*1.25),(0,y-step*1.5),(-r*.26,y-step*1.25), o=False)
        if licht:
            for j in range(4-i if i < 3 else 1): x = (j-(3-i)/2)*r*.52; f.ell((RD,YE,'#66ccff','#ff66cc')[(i+j)%4], x, y-2.4-abs(x)*.05, 2.2, o=False)
            if i < 3: [f.ell('#ffff99', q*r*.52, y-step*.55, 1.2, 1.7, o=False) for q in (-1,1)]
    if licht: f.star(YE, 0, y-step*1.6, 6.4, 2.8)
    return f
@ding_
def tanne(): return _tanne()
@ding_
def schneetanne(): return _tanne(1)
@ding_
def christbaum(): return _tanne(0, 1, 84, 32)
@ding_
def laubbaum():                                   # 3 = Laub
    f = Fig(); f.poly(BR, (-5,0),(-3,-26),(3,-26),(5,0)); f.line(BR, 3, (0,-22),(-9,-36)); f.line(BR, 3, (0,-22),(9,-36)); f.blob(3, 0, -50, 29, 25, 10, .14, 5); f.blob(11, 5, -42, 20, 14, 8, .14, 2, o=False); f.blob(3, -3, -52, 19, 15, 8, .14, 8, o=False); return f
@ding_
def bluetenbaum():
    import random; R = random.Random(4); f = D['laubbaum'](); 
    for i in range(22):
        a, r = R.uniform(0,6.3), math.sqrt(R.random()); f.ell(5, r*25*math.cos(a), -50+r*21*math.sin(a), 2, o=False)
    return f
@ding_
def apfelbaum():
    f = D['laubbaum'](); [f.ell(5, x, y, 2.7, o=False) for x,y in ((-18,-48),(-10,-60),(-6,-42),(3,-54),(12,-62),(16,-46),(6,-37),(22,-54),(-14,-37),(-1,-66))]; return f
@ding_
def birke():
    f = Fig(); f.poly(WH, (-3,0),(-2,-60),(2,-60),(3,0)); [f.rect(BK, -2.6+(i%2)*2.4, -8-i*9, -.2+(i%2)*2.6, -6.6-i*9, o=False) for i in range(6)]; f.line(WH, 1.8, (0,-34),(9,-48)); f.line(WH, 1.8, (0,-38),(-9,-52)); f.blob(3, 0, -60, 17, 24, 11, .16, 3); f.blob(3, -9, -44, 9, 10, 7, .1, 2); f.blob(3, 10, -42, 9, 10, 7, .1, 6); f.blob(11, 4, -54, 9, 13, 7, .1, 6, o=False); return f
@ding_
def kahl():
    f = Fig(); f.poly(DB, (-5,0),(-3,-30),(3,-30),(5,0)); 
    for a,b,c,d in ((0,-26,-14,-46),(0,-28,14,-48),(0,-28,2,-62),(-9,-39,-22,-44),(-10,-41,-12,-56),(9,-41,22,-46),(10,-43,12,-60),(1,-46,-7,-58),(1,-50,8,-62)): f.line(DB, 2.4, (a,b),(c,d))
    return f
@ding_
def schneebaum():
    f = D['kahl'](); [f.line(WH, 1.4, (a,b-1.6),(c,d-1.6), o=False) for a,b,c,d in ((-7,-37,-13,-46),(8,-40,14,-48),(-11,-41,-21,-44.6),(11,-43,21,-46.6))]; return f
@ding_
def busch(): f = Fig(); f.blob(3, 0, -9, 16, 10, 9, .15, 2); f.blob(11, 3, -6, 10, 5, 7, .1, 3, o=False); return f
@ding_
def bluetenbusch(): f = D['busch'](); [f.ell(5, x, y, 1.9, o=False) for x,y in ((-10,-8),(-5,-14),(1,-10),(6,-15),(10,-8),(-2,-5),(12,-12))]; return f
@ding_
def schilf(): f = Fig(); f.out=.5; [f.line(DG, 1.6, (x,0),(x+d,-h)) for x,d,h in ((-6,-3,20),(-3,0,27),(0,2,22),(4,3,29),(7,5,18))]; [f.line(BR, 3.2, (x,-h+2),(x+.4,-h-5)) for x,h in ((-3,27),(7,29))]; return f
@ding_
def gras(): f = Fig(); f.out=0; [f.line(3, 1.1, (x,0),(x+d,-h)) for x,d,h in ((-3,-2,6),(0,0,8),(3,2,6))]; return f
def blume(kind):
    def g():
        f = Fig(); f.out=.5
        if kind == 'tulpe': f.line(DG, 1.3, (0,0),(0,-9)); f.rot(DG, 2.4, -4, 1.2, 4, 25); f.poly(1,(-3,-9),(-3.4,-15),(-1.4,-13),(0,-16),(1.4,-13),(3.4,-15),(3,-9))
        elif kind == 'glocke': f.line(DG, 1.2, (-2,0),(0,-9),(3,-11)); f.poly(YE,(1,-14),(6,-13),(7,-8),(1,-8)); f.ell('#ffff66', 0, -11.4, 2.8, 3.2)
        elif kind == 'margerite': f.line(DG, 1.2, (0,0),(0,-7)); [f.ell(1, 2.6*math.cos(i*1.257), -9+2.6*math.sin(i*1.257), 1.8) for i in range(5)]; f.ell(5, 0, -9, 1.6, o=False)
        elif kind == 'krokus': f.poly(1,(-2,-1),(-3,-7),(-1,-5),(0,-8),(1,-5),(3,-7),(2,-1)); f.line('#ff9900', 1, (0,-5),(0,-7), o=False)
        elif kind == 'sonnenblume': f.line(DG, 2.2, (0,0),(0,-30)); f.rot(DG, 5, -12, 5, 2.4, -25); f.rot(DG, -5, -18, 5, 2.4, 25); f.star(YE, 0, -34, 9.6, 5.4, 11); f.ell(DB, 0, -34, 4.6, o=False)
        elif kind == 'rose': f.line(DG, 1.2, (0,0),(0,-8)); f.ell(1, 0, -10, 3.4); f.ell(9, .4, -9.8, 1.8, o=False)
        elif kind == 'schneeglocke': f.line(DG, 1, (0,0),(0,-9),(3,-9)); f.poly(WH,(1.4,-8.6),(4.6,-8.6),(5,-4),(3,-3),(1,-4))
        elif kind == 'pfingstrose': f.line(DG, 1.4, (0,0),(0,-9)); f.rot(DG, 4, -4, 4, 1.8, -20); f.blob('#ff6699', 0, -12, 6, 5.4, 8, .1, 2); f.ell('#cc3366', 0, -12, 2.6, 2.2, o=False)
        elif kind == 'seerose': f.ell(DG, -4, 0, 6, 2.2); f.ell(DG, 5, 1, 5, 2); f.star('#ffccff', 0, -2, 5.4, 3, 7); f.ell(YE, 0, -2, 1.4, o=False)
        return f
    return g
for k in 'tulpe glocke margerite krokus sonnenblume rose schneeglocke pfingstrose seerose'.split(): D[k] = blume(k)
@ding_
def pilz(): f = Fig(); f.poly('#ffffcc', (-2.4,0),(-1.8,-7),(1.8,-7),(2.6,0)); f.geo(1, Point(0,-6).buffer(6.4).intersection(box(-9,-14,9,-6)).buffer(.6)); [f.ell(5, x, y, 1.1, o=False) for x,y in ((-3,-8),(.4,-10.6),(3.4,-8))]; return f
@ding_
def kuerbis_(): f = Fig(); ding(f, 'kuerbis', 0, -5.6); return f
@ding_
def garbe(): f = Fig(); [f.line(c, 2, (0,-9),(d,-24)) for d,c in ((-9,YE),(-5,'#ffcc66'),(0,YE),(5,'#ffcc66'),(9,YE))]; f.poly('#cc9933', (-2.6,-10),(2.6,-10),(7,0),(-7,0)); [f.rot(YE, d*1.12, -27+abs(d)*.2, 1.8, 4.4, d*3) for d in (-9,-5,0,5,9)]; f.rect(RD, -3.4, -12, 3.4, -9.4); return f
@ding_
def strohballen(): f = Fig(); f.ell('#cc9933', 7, -10, 9, 10); f.ell('#ffcc66', -3, -10, 9, 10); f.ell('#cc9933', -3, -10, 5.6, 6.4, o=False); f.ell('#ffcc66', -3, -10, 3, 3.6, o=False); return f
@ding_
def laubhaufen():
    import random; R = random.Random(3); f = Fig(); f.blob('#cc6600', 0, -6, 18, 9, 9, .15, 2)
    for i in range(26): a, r = R.uniform(3.3,6.1), math.sqrt(R.random()); f.rot(('#ff9900','#ffcc00','#cc3300','#996633')[i%4], r*16*math.cos(a), -2+r*10*math.sin(a), 2.6, 1.5, R.uniform(0,180), o=False)
    return f
@ding_
def blatt(): f = Fig(); f.out=.4; f.rot(1, 0, -2, 3.4, 1.9, 30); f.thin(.5, (-3,-3.6),(3,-.4), c=9); return f
@ding_
def gemuese():                                    # Kiste voll Gemuese
    f = Fig(); f.rect(BR, -13, -9, 13, 0); f.thin(1, (-13,-4.6),(13,-4.6), c=DB)
    [f.ell(c, -10+i*5, -10-(i%2)*1.6, 3.4) for i,c in enumerate((5,5,5,5,5))]; [f.ell(3, -8+i*5.4, -13, 2.8) for i in range(4)]; return f
@ding_
def stein(): f = Fig(); f.geo(1, Polygon([(-9,0),(-7,-7),(0,-10),(7,-6),(9,0)]).buffer(1)); f.poly(9, (1,-1),(7,-5),(8,0), o=False); return f

# ===================== Haeuser =====================
def fenster(f, x, y, w=8, h=10, c=5, kreuz=1): f.rect(WH, x-w/2-1, y-h-1, x+w/2+1, y+1, o=False); f.rect(c, x-w/2, y-h, x+w/2, y, o=False); kreuz and (f.thin(.9, (x,y-h),(x,y), c=WH), f.thin(.9, (x-w/2,y-h*.55),(x+w/2,y-h*.55), c=WH))
def haus(w, wall, dach, fach=0, schnee=0, stock=2):
    """Wand 3, Dach 4, Fenster 5, Tuer 6"""
    def g():
        f = Fig(); f.out=1.1; H = wall; f.rect(GY, w*.24, -H-dach*.95, w*.24+8, -H-dach*.3); f.rect(3, -w/2, -H, w/2, 0)
        if fach:
            for x in (-w/2+1.2, -w/6, w/6, w/2-1.2): f.line(DB, 2.4, (x,-H),(x,-1), o=False, cap=2)
            for y in (-H+1, -H/2): f.line(DB, 2.4, (-w/2,y),(w/2,y), o=False, cap=2)
            f.thin(2, (-w/2+1,-H/2),(-w/6,-H), c=DB); f.thin(2, (w/2-1,-H/2),(w/6,-H), c=DB)
        else: f.rect(11, -w/2, -H, w/2, -H+3, o=False)
        f.poly(4, (-w/2-6,-H+1),(-w/2+9,-H-dach),(w/2-9,-H-dach),(w/2+6,-H+1)); [f.thin(.9, (-w/2+1+i*.6,-H-dach*i/4),(w/2-1-i*.6,-H-dach*i/4), c=12) for i in (1,2,3)]
        if schnee: f.geo(WH, Polygon([(-w/2-6,-H+1),(-w/2+9,-H-dach-2),(w/2-9,-H-dach-2),(w/2+6,-H+1),(w/2-2,-H-3),(w/4,-H-6),(w/8,-H-2),(-w/8,-H-7),(-w/4,-H-3),(-w/2.4,-H-6)]).buffer(.6)); f.rnd(WH, w*.24-1, -H-dach*.95-3, w*.24+9, -H-dach*.95+1, 1.4)
        if dach > 26: f.poly(3, (-7,-H-dach*.28),(-7,-H-dach*.62),(0,-H-dach*.86),(7,-H-dach*.62),(7,-H-dach*.28)); fenster(f, 0, -H-dach*.34, 6, 7); f.line(WH if schnee else 4, 2.6, (-9,-H-dach*.56),(0,-H-dach*.9),(9,-H-dach*.56))
        n = max(2, round(w/22)); fh = H/stock
        for s in range(stock):
            for i in range(n):
                x = (i-(n-1)/2)*w/n
                if s == 0 and i == n//2: f.rnd(6, x-5.4, -17, x+5.4, 0, 1.4, o=False); f.ell(YE, x+3, -8, .9, o=False); continue
                fenster(f, x, -s*fh-fh*.3, 7.4, min(10, fh*.5))
        return f
    return g
D['haus1'] = haus(62, 44, 30); D['haus2'] = haus(78, 46, 28, 1); D['haus3'] = haus(48, 60, 30, 0, 0, 3); D['haus4'] = haus(56, 26, 30, 1, 0, 1)
D['schneehaus1'] = haus(62, 44, 30, 0, 1); D['schneehaus2'] = haus(78, 46, 28, 1, 1); D['schneehaus3'] = haus(48, 60, 30, 0, 1, 3); D['schneehaus4'] = haus(56, 26, 30, 1, 1, 1)
def kirche(schnee=0):                             # 3 Wand, 4 Dach, 5 Fenster, 6 Tuer
    def g():
        f = Fig(); f.out=1.1; f.rect(3, -10, -46, 74, 0); f.poly(4, (-10,-45),(-4,-78),(70,-78),(80,-45)); [f.thin(1, (-7,-45-i*8),(77-i*2.4,-45-i*8), c=12) for i in (1,2,3)]
        if schnee: f.poly(WH, (-10,-50),(-4,-80),(70,-80),(80,-45),(64,-52),(48,-47),(30,-54),(12,-48), o=True)
        for x in (18, 38, 58): f.geo(WH, unary_union([box(x-5.4,-30,x+5.4,-10), Point(x,-30).buffer(5.4)]), o=False); f.geo(5, unary_union([box(x-4,-30,x+4,-11), Point(x,-30).buffer(4)]), o=False); f.thin(.8, (x,-34),(x,-11), c=WH); f.thin(.8, (x-4,-22),(x+4,-22), c=WH)
        f.rect(3, -34, -92, -4, 0); f.rect(11, -9, -92, -4, 0, o=False); f.rect(WH, -36, -93, -2, -90)
        f.poly(4, (-37,-92),(-19,-150),(-1,-92)); f.poly(12, (-19,-150),(-1,-92),(-10,-92), o=False)
        if schnee: f.poly(WH, (-37,-92),(-19,-152),(-14,-134),(-20,-112),(-26,-102)) 
        f.line(YE, 1.5, (-19,-150),(-19,-164)); f.line(YE, 1.5, (-23,-159),(-15,-159)); f.ell(YE, -19, -150, 2)
        f.ell(WH, -19, -76, 8); f.ell(BK, -19, -76, 6.6, o=False); f.ell(WH, -19, -76, 5.8, o=False); f.thin(1.1, (-19,-80.6),(-19,-76),(-15.6,-74)); 
        f.geo(5, unary_union([box(-23,-58,-15,-44), Point(-19,-58).buffer(4)]), o=False); f.geo(6, unary_union([box(-26,-18,-12,0), Point(-19,-18).buffer(7)]), o=False); f.thin(.8, (-19,-25),(-19,0)); return f
    return g
D['kirche'] = kirche(); D['schneekirche'] = kirche(1)
@ding_
def bude():                                       # Marktbude, Streifen 3
    f = Fig(); f.rect('#996633', -26, -34, 26, 0); f.rect(DB, -23, -32, 23, -15, o=False); f.rect('#cc9966', -28, -16, 28, -12); [f.thin(.8, (-26,-8+i*4),(26,-8+i*4), c=DB) for i in range(2)]
    [f.poly(3 if i%2 else WH, (-30+i*7.5,-33),(-27+i*6.75,-44),(-27+(i+1)*6.75,-44),(-30+(i+1)*7.5,-33)) for i in range(8)]; [f.ell(3 if i%2 else WH, -26.2+i*7.5, -33, 3.7, 2.6) for i in range(8)]
    return f
def ware(name):
    def g():
        f = D['bude']()
        if name == 'lebkuchen': [f.star('#cc6633', -18+i*9, -21.5, 4.6, 4.2, 5, -90 if i%2 else 90, o=False) for i in range(5)]; [f.ell(RD, -18+i*9, -21.5, 1.3, o=False) for i in range(5)]
        if name == 'kugeln': [f.ell((RD,YE,'#3399ff','#ff66cc',GN)[i%5], -20+i*5, -26+(i%2)*2, 2.4, o=False) for i in range(9)]; [f.star(YE, -14+i*14, -19, 3.4, 1.5, o=False) for i in range(3)]
        if name == 'wurst': [f.line('#cc6633', 2.6, (-19+i*7,-19),(-14+i*7,-19), o=False) for i in range(6)]; f.rect(GY, -22, -17.6, 22, -16, o=False); [f.thin(1, (-12+i*12,-23),(-10+i*12,-26),(-12+i*12,-29), c=LG) for i in range(3)]
        if name == 'obst': [f.ell((RD,'#ff9900',GN,'#ffff33')[i//4%4], -20+(i%16)*2.7, -18+(i%2)*-2.4, 1.9, o=False) for i in range(16)]
        if name == 'kerzen': [ (f.rect((RD,WH,'#ffcc99')[i%3], -20+i*6, -24+(i%2)*3, -17+i*6, -16, o=False), f.ell(YE, -18.5+i*6, -25.6+(i%2)*3, 1, 1.7, o=False)) for i in range(7)]
        if name == 'eis': [f.ell(c, -15+i*7.4, -20, 3, o=False) for i,c in enumerate(('#ff99cc','#ffffcc','#996633',GN,'#ff9900'))]; [f.poly('#cc9933', (-18+i*7.4,-19),(-12+i*7.4,-19),(-15+i*7.4,-14.6), o=False) for i in range(5)]
        if name == 'kuchen': [ (f.rect(('#cc9966','#ffccdd','#663300')[i%3], -20+i*10, -21, -12+i*10, -16, o=False), f.rect(WH, -20+i*10, -22.4, -12+i*10, -20.4, o=False)) for i in range(4)]
        if name == 'los': [f.rect((RD,YE,'#3399ff',GN)[i%4], -20+i*7, -27+(i%3)*2, -15+i*7, -17, o=False) for i in range(6)]
        g2 = mensch('steht', 'schuerze', ('kurz','dutt','locken')[len(name)%3], ('kappe','tuch',None)[len(name)%3]); k = Fig()
        # Verkaeufer schaut ueber die Theke
        for c, d in g2.sh:
            if isinstance(d, tuple):
                if d[1] < -30: k.sh.append(({3:RD,1:'#ffcc99',2:DB,5:WH,11:'#993333'}.get(c,c), d))
            else:
                q = unary_union([Polygon(z).buffer(0) for z in d]).intersection(box(-30,-70,30,-22))
                for p in polys(q): k.sh.append(({3:RD,1:'#ffcc99',2:DB,5:WH,4:'#336699',12:'#336699',11:'#993333'}.get(c,c), [list(p.exterior.coords)[:-1]]))
        n = next(i for i, (c, d) in enumerate(f.sh) if c == '#cc9966'); kk = Fig().add(k, 6, 11, .82); f.sh[n:n] = kk.sh; return f
    return g
for k in 'lebkuchen kugeln wurst obst kerzen eis kuchen los'.split(): D['bude_'+k] = ware(k)
@ding_
def scheune(): f = Fig(); f.out=1.1; f.rect('#993333', -40, -40, 40, 0); f.poly(4, (-46,-38),(-30,-66),(30,-66),(46,-38)); f.rect(WH, -14, -30, 14, 0, o=False); f.rect('#663333', -12, -28, 12, 0, o=False); f.thin(1.6, (-12,-28),(12,0), c=WH); f.thin(1.6, (12,-28),(-12,0), c=WH); [f.thin(.8, (x,-38),(x,0), c='#663333') for x in (-34,-27,-20,20,27,34)]; f.poly('#ffcc66', (-7,-46),(7,-46),(5,-54),(-5,-54), o=False); return f
@ding_
def stall():                                      # Stall von Bethlehem
    f = Fig(); f.out=1.1; f.rect(DB, -42, -44, 42, 0); f.rect('#332200', -38, -40, 38, -2, o=False); [f.line(BR, 4, (x,-44),(x,-1)) for x in (-41,41)]; f.poly('#cc9933', (-52,-40),(0,-70),(52,-40),(46,-37),(0,-60),(-46,-37)); [f.thin(1, (q*(8+i*9),-58+i*5),(q*(12+i*9),-50+i*5), c=BR) for i in range(4) for q in (-1,1)]; f.star('#ffff66', 0, -80, 11, 4.4, 8); f.poly('#ffcc66', (-34,-1),(34,-1),(28,-5),(-30,-4), o=False); return f
@ding_
def krippe(): f = Fig(); f.line(BR, 2, (-9,0),(7,-10)); f.line(BR, 2, (9,0),(-7,-10)); f.poly(YE, (-11,-10),(11,-10),(13,-16),(7,-14),(3,-18),(-2,-14),(-6,-18),(-13,-15)); f.ell(WH, 1, -14, 8, 3.6); f.ell('#ffcc99', -6, -16, 3.6); eye(f, -7, -16.4, .6); eye(f, -5, -16.4, .6); f.geo(YE, Point(-6,-16).buffer(6.4).difference(Point(-6,-16).buffer(5.4)), o=False); f.poly(BR, (-11,-10),(11,-10),(8,-5),(-8,-5)); return f

# ===================== Fahrzeuge =====================
def rad(f, x, y, r, sp=1, c=BK): f.geo(c, Point(x,y).buffer(r, quad_segs=5).difference(Point(x,y).buffer(r-1.3, quad_segs=5))); sp and [f.thin(.5, (x-r*math.cos(a),y-r*math.sin(a)),(x+r*math.cos(a),y+r*math.sin(a)), c=GY) for a in (0,1.05,2.1)]
def radler(kl='hose', ha='kurz', hu='helm', kind=0, ex=None):
    def g():
        k = .8 if kind else 1; f = Fig(); rad(f, -12*k, -8*k, 8*k); rad(f, 14*k, -8*k, 8*k); f.line(6, 1.7, (-12*k,-8*k),(-4*k,-20*k),(9*k,-20*k),(1*k,-8*k),(-4*k,-20*k)); f.line(6, 1.7, (-12*k,-8*k),(1*k,-8*k)); f.line(BK, 1.6, (14*k,-8*k),(9*k,-24*k),(13*k,-26*k)); f.line(BK, 2.4, (-7*k,-22*k),(-1*k,-22*k))
        m = mensch('rad', kl, ha, hu, None, kind, extra=ex); f.add(m, -4*k, 1 if not kind else 4); return f
    return g
D['radler1'] = radler(); D['radler2'] = radler('kleid','lang','stroh'); D['radler3'] = radler('kurz','kurz','helm',1); D['radler4'] = radler('winter','kurz','muetze'); D['radler5'] = radler('hose','lang','kappe',0,'rucksack')
@ding_
def fahrrad(): f = Fig(); rad(f, -12, -8, 8); rad(f, 14, -8, 8); f.line(3, 1.7, (-12,-8),(-4,-20),(9,-20),(1,-8),(-4,-20)); f.line(3, 1.7, (-12,-8),(1,-8)); f.line(BK, 1.6, (14,-8),(9,-24),(13,-26)); f.line(BK, 2.4, (-7,-22),(-1,-22)); return f
@ding_
def bollerwagen(): f = Fig(); f.line(BR, 1.6, (17,-8),(33,-20)); f.poly('#cc9966', (-18,-17),(18,-17),(16,-7),(-16,-7)); f.rnd('#cccccc', -13, -27, -3, -14, 2); f.rnd(BR, 0, -25, 11, -15, 3); [f.thin(.9, (0+i*11,-23),(0+i*11,-17), c=DB) for i in range(2)]; f.poly('#cc9966', (-18,-17),(18,-17),(16,-7),(-16,-7)); [f.thin(.8, (-17,-14+i*3),(17,-14+i*3), c=BR) for i in range(2)]; [rad(f, x, -5, 5) for x in (-11,11)]; [f.blob(GN, -18+i*36, -21, 3.4, 5, 6, .1, i) for i in range(2)]; return f
@ding_
def kinderwagen(): f = Fig(); f.line(GY, 1.5, (-9,-5),(9,-13)); f.line(GY, 1.5, (9,-5),(-9,-13)); f.geo(3, Point(0,-17).buffer(12).intersection(box(-20,-17,20,0))); f.geo(11, Point(0,-17).buffer(12).intersection(box(-1,-30,20,-17))); f.ell('#ffcc99', -4, -18, 3.4); eye(f, -5, -18.4, .6); f.line(GY, 1.6, (-11,-17),(-19,-24)); [rad(f, x, -4.4, 4.4) for x in (-9,9)]; return f
@ding_
def traktor():
    f = Fig(); f.rect(3, 4, -28, 32, -11); f.rect(11, 4, -15, 32, -11, o=False); f.line(BK, 2.4, (24,-28),(24,-39)); f.geo(3, Polygon([(-17,-52),(6,-52),(6,-49),(-17,-49)]).buffer(1)); [f.line(BK, 1.6, (x,-49),(x,-24)) for x in (-15,5)]
    m = mensch('sitzt', 'latz', 'kurz', 'stroh'); s = {1:'#ffcc99',2:DB,3:'#cc3333',4:'#336699',5:RD,6:BK,9:'#cc9966',12:'#003366',11:'#993333'}; k = Fig(); k.sh = [(s.get(c,c), d) for c,d in m.sh]; k.sil = m.sil; f.add(k, -8, -16, .74); f.poly(3, (-20,-26),(-2,-26),(5,-14),(-20,-14)); rad(f, 25, -8, 8, 0); f.ell(YE, 25, -8, 3.4); f.ell(BK, -10, -14, 14); f.ell(YE, -10, -14, 6.6, o=False); f.ell(BK, -10, -14, 2, o=False); f.ell('#ffff66', 32, -23, 1.8); return f
@ding_
def erntewagen():
    f = Fig(); f.blob(YE, 0, -31, 30, 13, 11, .12, 3); [f.thin(1, (-20+i*8,-26),(-17+i*8,-38), c='#cc9933') for i in range(6)]; f.poly('#cc9966', (-32,-24),(32,-24),(28,-9),(-28,-9)); [f.thin(1, (-31,-19+i*5),(31,-19+i*5), c=BR) for i in range(2)]; [f.ell((RD,'#ff9900',GN)[i%3], -28+i*7, -25, 3.6) for i in range(9)]; [ (rad(f, x, -8, 8, 0, DB), [f.thin(1.2, (x-7*math.cos(a),-8-7*math.sin(a)),(x+7*math.cos(a),-8+7*math.sin(a)), c=DB) for a in (0,.785,1.57,2.36)]) for x in (-18,18)]; f.line(DB, 2, (31,-10),(46,-8)); return f
@ding_
def kutsche():
    f = Fig(); f.line(DB, 2, (28,-10),(48,-16)); f.poly(3, (-28,-26),(26,-26),(22,-9),(-22,-9)); f.line(YE, 1.4, (-27,-23),(25,-23), o=False); s = [{1:'#ffcc99',2:DB,3:c,4:'#336699',5:h,6:BK,9:'#cc9966',12:'#003366',11:'#993333'} for c,h in (('#3399cc',RD),('#ff99cc',WH),('#339933',YE))]
    for i,(x,p,hu) in enumerate(((-16,'winkt','hut'),(-3,'steht','stroh'),(12,'jubelt','kranz'))):
        m = mensch(p, 'hose', 'kurz', hu, view='v'); k = Fig(); k.sh = [(s[i].get(c,c), d) for c,d in m.sh]; k.sil = m.sil; f.add(k, x, -7, .72)
    f.poly(3, (-28,-26),(26,-26),(22,-9),(-22,-9)); f.line(YE, 1.6, (-26,-22),(24,-22), o=False); [ (rad(f, x, -9, 9, 0, DB), [f.thin(1.2, (x-8*math.cos(a),-9-8*math.sin(a)),(x+8*math.cos(a),-9+8*math.sin(a)), c=DB) for a in (0,.785,1.57,2.36)]) for x in (-17,16)]; return f
@ding_
def schlitten(): f = Fig(); f.line(BR, 1.8, (-14,-1),(11,-1),(16,-5),(14,-9)); f.line(BR, 1.6, (-8,-1),(-8,-7)); f.line(BR, 1.6, (6,-1),(6,-7)); f.rnd('#cc9966', -14, -9.6, 11, -6.4, 1); return f
def schlittler(n):
    def g():
        f = D['schlitten'](); m = mensch('boden','winter','kurz' if n == 1 else 'zopf','muetze',None,1); f.add(m, -4, -9)
        if n == 2: m2 = mensch('boden','winter','kurz','muetze',None,1); s = {3:5,5:3,11:13,13:11,1:1}; k = Fig(); k.sh=[(s.get(c,c),d) for c,d in m2.sh]; k.sil=m2.sil; f.add(k, 4, -9)
        return f
    return g
D['schlittler1'] = schlittler(1); D['schlittler2'] = schlittler(2)
@ding_
def segelboot(): f = Fig(); f.line(DB, 1.8, (0,-8),(0,-62)); f.poly(WH, (3,-60),(3,-14),(27,-14)); f.poly(3, (-3,-54),(-3,-14),(-18,-14)); f.poly(3, (10,-30),(18,-30),(27,-14),(18,-14), o=False); f.poly(RD, (0,-68),(9,-65),(0,-62)); f.geo(4, Polygon([(-24,-10),(28,-10),(20,0),(-18,0)]).buffer(1)); f.line(WH, 1.6, (-23,-7),(25,-7), o=False); return f
@ding_
def ruderboot():
    f = Fig(); s = {1:'#ffcc99',2:DB,3:3,4:'#336699',5:YE,6:BK,9:'#cc9966',12:'#003366'}
    for x,p,h,fl in ((-9,'sitzt','stroh',1),(12,'sitzt','kappe',-1)):
        m = mensch(p,'hose','kurz',h); k = Fig(); k.sh=[(s.get(c,c),d) for c,d in m.sh]; k.sil=m.sil; f.add(k, x, -1, .8, fl)
    f.line(BR, 1.6, (-6,-14),(12,2)); f.geo(4, Polygon([(-27,-10),(27,-10),(19,0),(-19,0)]).buffer(1)); f.line(WH, 1.4, (-26,-7),(26,-7), o=False); return f
@ding_
def heissluft():
    f = Fig(); [f.line(BR, .9, (x,-13),(x*3,-38)) for x in (-6,-2,2,6)]; f.rnd(BR, -8, -14, 8, 0, 2); [f.thin(.7, (-8,-10+i*4),(8,-10+i*4), c=DB) for i in range(2)]; g = unary_union([Point(0,-66).buffer(29, quad_segs=6), Polygon([(-25,-52),(25,-52),(10,-34),(-10,-34)])]).convex_hull
    f.geo(3, g); f.geo(5, g.intersection(affinity.scale(Point(0,-66).buffer(29), .66, 1.3)), o=False); f.geo(3, g.intersection(affinity.scale(Point(0,-66).buffer(29), .28, 1.3)), o=False); [ (f.ell('#ffcc99', x, -17, 3), f.ell(DB, x, -19, 3, 1.6, o=False)) for x in (-3.6,3.6)]; return f
@ding_
def flugdrachen(): f = Fig(); f.poly(3, (0,-34),(12,-18),(0,0),(-12,-18)); f.poly(5, (0,-34),(12,-18),(0,-18), o=False); f.poly(5, (0,0),(-12,-18),(0,-18), o=False); eye(f, -3, -22, 1.2); eye(f, 3, -22, 1.2); f.thin(1, (-3.4,-15),(0,-12.6),(3.4,-15)); f.line(BK, .7, (0,0),(-5,8),(2,14),(-4,22), o=True); [f.poly((RD,YE,'#3399ff')[i], (x-4,y-2),(x+4,y+2),(x+4,y-2),(x-4,y+2)) for i,(x,y) in enumerate(((-4.6,8),(1,14),(-3.4,21)))]; return f

# ===================== Jahrmarkt, Spielplatz, Moebel im Freien =====================
@ding_
def riesenrad():
    f = Fig(); cy = -82; R = 66; [f.line(3, 4, (0,cy),(q*34,0)) for q in (-1,1)]; f.geo(LG, Point(0,cy).buffer(R, quad_segs=8).difference(Point(0,cy).buffer(R-3, quad_segs=8))); f.geo(LG, Point(0,cy).buffer(R-17, quad_segs=7).difference(Point(0,cy).buffer(R-19, quad_segs=7)))
    for i in range(10):
        a = i*.6283+.2; x, y = R*math.cos(a), cy+R*math.sin(a); f.line(GY, 1.5, (0,cy),(x,y)); c = (RD,YE,'#3399ff',GN,'#ff66cc')[i%5]
        f.poly(c, (x-8,y+8),(x+8,y+8),(x+6,y+15),(x-6,y+15)); f.poly(c, (x-9,y),(x,y-5),(x+9,y)); [f.line(GY, .9, (x+q*7,y),(x+q*7,y+8)) for q in (-1,1)]; [ (f.ell('#ffcc99', x+q*3.4, y+5.4, 2.5), f.ell((DB,'#ffcc33',BK)[(i+q)%3], x+q*3.4, y+3.8, 2.5, 1.4, o=False)) for q in (-1,1)]
    f.star(YE, 0, cy, 11, 5, 8); f.ell(3, 0, cy, 4, o=False); f.rect(BR, -44, -4, 44, 0); return f
@ding_
def karussell():
    f = Fig(); f.out=1.1; f.ell(BR, 0, -3, 54, 6); f.rect(YE, -7, -52, 7, -4); [f.thin(1, (-7,-46+i*9),(7,-42+i*9), c=RD) for i in range(5)]
    P = D['pferd']()
    for x,y,c,fl in ((-36,-7,WH,1),(-12,-3,'#996633',1),(14,-9,'#ffcc99',1),(38,-6,GY,1)):
        f.line(YE, 1.4, (x,-56),(x,y-8)); q = Fig(); q.sh=[({1:c,9:c,2:'#663300'}.get(k,k),d) for k,d in P.sh]; q.sil=P.sil; f.add(q, x, y, .46); m = mensch('sitzt','hose',('zopf','kurz','lang','locken')[int(x)%4],None,None,1); s={1:'#ffcc99',2:DB,3:(RD,'#3399ff','#ff66cc',GN)[int(x)%4],4:'#336699',6:BK,5:YE,9:'#cc9966',12:'#003366'}; q=Fig(); q.sh=[(s.get(k,k),d) for k,d in m.sh]; q.sil=m.sil; f.add(q, x-3, y-11, .62)
    n = 12
    for i in range(n): x0, x1 = -56+i*112/n, -56+(i+1)*112/n; f.poly(3 if i%2 else WH, (x0,-54),(x1,-54),(x1*.12,-84),(x0*.12,-84)); f.ell(WH if i%2 else 3, (x0+x1)/2, -53, 4.8, 4)
    f.ell(YE, 0, -86, 4); f.poly(RD, (0,-98),(13,-94),(0,-90)); f.line(DB, 1.2, (0,-86),(0,-98)); return f
@ding_
def festzelt(): f = Fig(); f.out=1.1; n = 9; W = 72; [f.rect(3 if i%2 else WH, -W+i*2*W/n, -34, -W+(i+1)*2*W/n, 0) for i in range(n)]; f.rect('#663300', -15, -27, 15, 0, o=False); [f.poly(3 if i%2 else WH, (-W-5+i*2*(W+5)/n,-32),(-W-5+(i+1)*2*(W+5)/n,-32),(-W*.55+(i+1)*2*W*.55/n,-62),(-W*.55+i*2*W*.55/n,-62)) for i in range(n)]; [ (f.line(DB, 1.2, (x,-61),(x,-76)), f.poly(5, (x,-76),(x+13,-72),(x,-68))) for x in (-34,0,34)]; return f
@ding_
def maibaum(): f = Fig(); f.poly(WH, (-2,0),(-1.4,-130),(1.4,-130),(2,0)); [f.poly('#3366cc', (-1.9,-4-i*12),(1.9,-10-i*12),(1.9,-14-i*12),(-1.9,-8-i*12), o=False) for i in range(10)]; f.geo(DG, affinity.scale(Point(0,-104).buffer(18).difference(Point(0,-104).buffer(13.6)), 1, .42)); f.geo(DG, affinity.scale(Point(0,-84).buffer(25).difference(Point(0,-84).buffer(20)), 1, .4)); [f.thin(1.7, (x,y),(x+2,y+14), c=c) for x,y,c in ((-17,-103,RD),(-9,-98,YE),(9,-98,'#3399ff'),(17,-103,'#ff66cc'),(-24,-82,'#3399ff'),(-12,-76,RD),(12,-76,YE),(24,-82,GN))]; f.blob(DG, 0, -138, 9, 12, 8, .15, 2); return f
@ding_
def tisch(): f = Fig(); [f.line(BR, 2.2, (x,-14),(x-q*4,0)) for x,q in ((-20,1),(20,-1))]; f.rect(WH, -26, -17, 26, -13); f.poly(3, (-26,-13),(26,-13),(26,-8),(-26,-8)); [f.poly(WH, (-24+i*9,-13),(-18+i*9,-13),(-21+i*9,-9), o=False) for i in range(6)]; return f
@ding_
def festtafel():
    f = D['tisch'](); g = Fig(); ding(g, 'torte', -13, -19); f.add(g); g = Fig(); ding(g, 'krug', 3, -20); f.add(g, 0, 0); f.ell(WH, 15, -17.6, 6, 1.6); f.ell('#cc6600', 15, -20, 4.4, 2.6); f.rect('#3399cc', 21, -23, 24, -17); return f
@ding_
def bank(): f = Fig(); [f.line(BK, 1.8, (x,-20),(x,0)) for x in (-15,15)]; f.rnd(3, -19, -21, 19, -17, .8); f.rnd(3, -19, -15.6, 19, -12, .8); f.rnd(11, -20, -9.4, 20, -6, .8); return f
@ding_
def picknick():
    f = Fig(); f.poly(3, (-22,0),(-14,-13),(24,-13),(18,0)); [f.thin(1.4, (-22+i*10,0),(-14+i*9.5,-13), c=WH) for i in range(5)]; [f.thin(1.4, (-20+i*3,-4-i*4.4),(19+i*2,-4-i*4.4), c=WH) for i in range(2)]; g = Fig(); ding(g, 'korb', -6, -13); f.add(g); f.ell(WH, 8, -6, 5, 2); f.ell(RD, 7, -7.4, 1.8); f.ell(GN, 10, -7.4, 1.8); f.rect('#3399cc', 14, -15, 17, -8); return f
@ding_
def schirmliege():
    f = Fig(); f.line(WH, 1.8, (-4,-2),(3,-44)); n=6; g = Point(3,-32).buffer(25, quad_segs=6).intersection(box(-30,-70,40,-36)); f.geo(3, g); [f.geo(WH, g.intersection(Polygon([(3,-60),(3-25+i*8.4,-34),(3-25+(i+1)*8.4,-34)])), o=False) for i in (0,2,4)]; f.poly(5, (6,-3),(28,-3),(38,-13),(35,-15),(26,-7),(6,-7)); return f
@ding_
def sandburg(): f = Fig(); f.poly('#ffcc66', (-16,0),(-12,-9),(12,-9),(16,0)); [f.rect('#ffcc66', x-3.4, -h, x+3.4, -6) for x,h in ((-9,16),(0,21),(9,16))]; [f.rect('#cc9933', x-1, -h+4, x+1, -h+8, o=False) for x,h in ((-9,16),(0,21),(9,16))]; f.line(DB, .8, (0,-21),(0,-30)); f.poly(RD, (0,-30),(7,-28),(0,-25.6)); return f
@ding_
def ball(): f = Fig(); f.ell(WH, 0, -5.4, 5.4); f.poly(3, (0,-5.4),(5.2,-7),(4,-2)); f.poly(5, (0,-5.4),(-4,-9),(1,-10.6),o=False); f.poly('#3399ff', (0,-5.4),(-5,-4),(-2,-.6),o=False); return f
@ding_
def zelt(): f = Fig(); f.poly(3, (-24,0),(0,-32),(24,0)); f.poly(11, (0,-32),(24,0),(34,-4),(10,-34)); f.poly('#ffffcc', (-8,0),(0,-24),(8,0)); f.poly(BK, (-4,0),(0,-20),(4,0), o=False); return f
@ding_
def feuer(): f = Fig(); [f.line(DB, 3.4, (-11,-1),(9,-5)) , f.line(BR, 3.4, (11,-1),(-9,-5))]; f.out=.6; f.poly('#ff3300', (-10,-4),(-12,-15),(-6,-11),(-4,-25),(1,-16),(5,-29),(7,-14),(12,-18),(10,-4)); f.poly('#ff9900', (-7,-4),(-6,-11),(-2,-9),(0,-19),(4,-11),(7,-12),(7,-4), o=False); f.poly('#ffff66', (-3,-4),(-1,-10),(3,-12),(4,-4), o=False); return f
@ding_
def osterfeuer(): f = Fig(); g = D['feuer'](); [f.line((DB,BR)[i%2], 3.4, (-26+i*3,-1),(-14+i*4,-22+abs(i-4)*3)) for i in range(10)]; f.add(g, 0, -4, 2.1); return f
@ding_
def schaukel():
    f = Fig(); [f.line(BR, 2.8, (x,-54),(x+q*9,0)) for x in (-26,26) for q in (-1,1)]; f.line(BR, 2.8, (-28,-54),(28,-54)); m = mensch('sitzt','kleid','zopf',None,None,1); s={1:1,3:3,4:4}; f.line(BK, .9, (-4,-53),(8,-16)); f.add(m, 6, -9, .9); f.line(BK, .9, (4,-53),(12,-17)); f.rect(RD, 3, -17, 14, -15); return f
@ding_
def wippe():
    f = Fig(); f.poly(BR, (-6,0),(0,-9),(6,0)); f.line(3, 3, (-30,-3),(30,-15)); a = mensch('sitzt','hose','kurz',None,None,1); b = mensch('sitzt','kleid','zopf',None,None,1); f.add(a, -28, 3, .84); s={3:5,5:3,11:13,13:11}; k=Fig(); k.sh=[(s.get(c,c),d) for c,d in b.sh]; k.sil=b.sil; f.add(k, 28, -8, .84, -1); return f
@ding_
def zaun(): f = Fig(); [f.rect(3, -30, y, 30, y+3) for y in (-13,-6)]; [f.poly(3, (x-2.4,0),(x-2.4,-16),(x,-19),(x+2.4,-16),(x+2.4,0)) for x in range(-27,28,9)]; return f
@ding_
def wegweiser(): f = Fig(); f.line(BR, 2.6, (0,0),(0,-38)); f.poly('#ffcc66', (-2,-38),(16,-38),(21,-34),(16,-30),(-2,-30)); f.poly('#ffcc66', (2,-28),(-14,-28),(-19,-24),(-14,-20),(2,-20)); [f.thin(1, (1,-35+i*2),(14,-35+i*2)) for i in range(2)]; f.thin(1, (-13,-24),(-1,-24)); return f
@ding_
def wimpel():                                     # Wimpelkette, 120 breit
    f = Fig(); f.out=.6; Y = lambda x: -abs(x*x)/260; f.line(BK, .9, *[(x, Y(x)) for x in range(-60,61,12)]); [f.poly((3,YE,'#3399ff',WH,GN)[i%5], (x-4.6,Y(x)),(x+4.6,Y(x)),(x,Y(x)+11)) for i,x in enumerate(range(-52,53,13))]; return f
@ding_
def lichterkette(): f = Fig(); f.out=.5; Y = lambda x: -abs(x*x)/260; f.line(BK, .8, *[(x, Y(x)) for x in range(-60,61,12)]); [ (f.ell('#ffcc33', x, Y(x)+3.6, 2.7, 3.3), f.ell('#ffffcc', x, Y(x)+3.4, 1.4, 1.8, o=False)) for x in range(-52,53,13)]; return f
@ding_
def brunnen(): f = Fig(); f.rect(GY, -20, -13, 20, 0); f.ell(LG, 0, -13, 21, 4); f.ell('#66ccff', 0, -13, 17, 2.8, o=False); [f.thin(.9, (-20+i*10,-9),(-20+i*10,0), c='#666666') for i in range(1,4)]; f.line(GY, 4, (0,-13),(0,-34)); f.ell(LG, 0, -34, 10, 3); [f.thin(1.2, (q*8,-34),(q*12,-26),(q*13,-14), c='#99ccff') for q in (-1,1)]; return f
@ding_
def osterbrunnen():
    f = D['brunnen'](); cs = (RD,YE,'#3399ff','#ff66cc',WH,'#ff9900')
    for q in (-1,1): f.line(DG, 4, *[(q*20*math.cos(t), -14-46*math.sin(t)) for t in (0,.3,.6,.9,1.2,1.57)])
    f.line(DG, 4, (-15,-40),(0,-34),(15,-40)); f.blob(DG, 0, -64, 7, 7, 8, .1, 2)
    for i in range(15): t = i*math.pi/14; f.ell(cs[i%6], 20*math.cos(t), -14-46*math.sin(t), 2.3, 2.9)
    [f.ell(cs[(i+2)%6], -14+i*4.6, -39+abs(3-i)*-.4+3, 2, 2.6) for i in range(7)]; return f
@ding_
def eierbaum(): f = Fig(); [f.line(BR, 2, (0,0),(0,-30)), f.line(BR, 1.5, (0,-16),(-15,-34)), f.line(BR, 1.5, (0,-18),(15,-36)), f.line(BR, 1.5, (0,-26),(-5,-44)), f.line(BR, 1.5, (0,-26),(7,-46)), f.line(BR, 1.3, (-8,-25),(-19,-26)), f.line(BR, 1.3, (8,-27),(19,-27))]; [ (f.thin(.6, (x,y-6),(x,y-2)), f.ell(c, x, y, 2.7, 3.5), f.thin(.9, (x-2.4,y),(x+2.4,y), c=WH)) for x,y,c in ((-15,-28,RD),(15,-29,'#3399ff'),(-5,-37,YE),(7,-39,'#ff66cc'),(-19,-20,GN),(19,-21,'#ff9900'),(-9,-17,'#9966cc'),(10,-19,RD))]; [f.ell(GN, x, y, 1.5, o=False) for x,y in ((-12,-31),(12,-33),(-3,-41),(5,-43),(-2,-22))]; return f
@ding_
def osterei(): f = Fig(); f.ell(1, 0, -4.6, 3.7, 4.7); f.thin(1.1, (-3.5,-5),(-1.8,-6.4),(0,-5),(1.8,-6.4),(3.5,-5), c=5); return f
@ding_
def eiernest(): f = Fig(); [f.ell(c, x, y, 2.7, 3.5) for c,x,y in ((RD,-5,-7),('#3399ff',0,-8.6),(YE,5,-7))]; f.geo(GN, Polygon([(-10,-5),(-6,-4),(-3,-6),(0,-4),(4,-6),(7,-4),(10,-6),(8,0),(-8,0)]).buffer(.5)); return f

# ===================== Advent, Weihnachten, Winter =====================
@ding_
def schneemann():
    f = Fig(); f.ell(WH, 0, -10, 13, 11); f.ell(WH, 0, -27, 9.4, 9); f.ell(WH, 0, -41, 7.4, 7); f.line(DB, 1.5, (8,-29),(19,-38)); f.line(DB, 1.5, (-8,-29),(-18,-34)); [eye(f, 0, y, 1.3) for y in (-32,-27,-22)]; eye(f, -2.4, -43, 1.1); eye(f, 2.4, -43, 1.1); f.poly('#ff6600', (0,-41.6),(9,-39.6),(0,-38.8)); f.rnd(5, -7, -36.6, 7, -33, 1.4); f.line(5, 3, (4,-34),(6,-26)); f.ell(BK, 0, -46.6, 9, 1.6); f.rect(BK, -5.4, -56, 5.4, -46); f.rect(5, -5.4, -50, 5.4, -47.6, o=False); return f
@ding_
def schneehaufen(): f = Fig(); f.out=.4; f.blob(WH, 0, -4, 20, 7, 9, .15, 2); f.thin(1, (-10,-2),(-2,-4),(6,-2), c='#99ccff'); return f
@ding_
def iglu(): f = Fig(); f.geo(WH, Point(0,0).buffer(24, quad_segs=6).intersection(box(-30,-30,30,0))); [f.thin(.9, (-22+i*2.6,-8*i-1),(22-i*2.6,-8*i-1), c='#99ccff') for i in (1,2)]; [f.thin(.9, (x,y),(x,y+8), c='#99ccff') for x,y in ((-14,-9),(12,-9),(-7,-17),(6,-17),(0,-24))]; f.geo(LG, Point(0,0).buffer(10).intersection(box(-30,-30,30,0))); f.geo('#336699', Point(0,0).buffer(7).intersection(box(-30,-30,30,0)), o=False); return f
@ding_
def futterhaus(): f = Fig(); f.line(BR, 2, (0,0),(0,-26)); f.rect('#cc9966', -9, -28, 9, -25); [f.line('#cc9966', 1.4, (x,-28),(x,-37)) for x in (-7,7)]; f.poly(BR, (-13,-36),(0,-46),(13,-36)); f.poly(WH, (-12,-38),(0,-48),(12,-38),(5,-40),(0,-42),(-5,-40)); f.ell(RD, -2, -30, 2, 1.8); f.ell(BK, 1, -31.6, 1.5); return f
@ding_
def adventskranz():                               # gross, auf dem Marktplatz
    f = Fig(); f.geo('#339966', affinity.scale(Point(0,-9).buffer(35, quad_segs=6), 1, .34)); f.geo('#006633', affinity.scale(Point(0,-10).buffer(22, quad_segs=5), 1, .28), o=False)
    [f.ell(RD, 31*math.cos(a*.7), -9+10*math.sin(a*.7), 2.4, o=False) for a in range(9)]
    for x,y in ((-10,-17),(14,-16),(-22,-9),(18,-4)): f.rect(RD, x-4.4, y-19, x+4.4, y); f.rect('#ff6666', x-4.4, y-19, x-2.6, y, o=False); f.thin(.8, (x,y-19),(x,y-21)); f.rot(YE, x, y-25, 2.8, 5, 0); f.rot('#ffff99', x, y-24, 1.3, 2.6, 0, o=False)
    [f.rot('#339966', -28+i*7, -1.5-(i%2)*2+ (3 if 2<i<6 else 0), 5, 2.4, 20 if i%2 else -20) for i in range(9)]; f.poly(YE, (-3,3),(-9,-1),(-9,7)); f.poly(YE, (-3,3),(3,-1),(3,7)); return f
@ding_
def herrnhuter():                                 # der Stern mit vielen Zacken
    f = Fig(); f.out=.7; [f.poly((3,'#ffff99')[i%2], (3.6*math.cos(a-.3),-14+3.6*math.sin(a-.3)),(14*math.cos(a),-14+14*math.sin(a)),(3.6*math.cos(a+.3),-14+3.6*math.sin(a+.3))) for i,a in ((i,i*2*math.pi/14) for i in range(14))]; [f.poly((3,'#ffffcc')[(i+1)%2], (0,-14),(9*math.cos(a-.24),-14+9*math.sin(a-.24)),(9*math.cos(a+.24),-14+9*math.sin(a+.24)), o=False) for i,a in ((i,i*2*math.pi/8+.2) for i in range(8))]; f.line(BK, .7, (0,-28),(0,-36)); return f
@ding_
def pyramide():                                   # Weihnachtspyramide
    f = Fig(); f.out=1; 
    for i,(w,y) in enumerate(((31,0),(24,-28),(17,-54))):
        f.rect('#cc9966', -w, y-4, w, y); f.rect(BR, -w, y-1.4, w, y, o=False); h = 24 if i < 2 else 20; [f.line('#cc9966', 1.6, (x,y-4),(x,y-h-3)) for x in (-w+4,w-4)]
        for j in range(4-i): x = (j-(3-i)/2)*11.4; f.poly((RD,WH,'#3366cc',DG)[(i+j)%4], (x-3,y-4),(x-2,y-12),(x+2,y-12),(x+3,y-4)); f.ell('#ffcc99', x, y-14, 2.7); f.ell((BK,YE)[j%2], x, y-16, 2.4, 1.4, o=False)
        [ (f.rect(WH, x-1.1, y-11, x+1.1, y-4), f.rot(YE, x, y-13, 1.3, 2.3, 0)) for x in (-w-2,w+2)]
    f.line(BR, 1.6, (0,-54),(0,-84)); f.rect('#cc9966', -17, -80, 17, -77); [f.poly('#ffcc66', (0,-83),(x,-88+abs(x)*.05),(x*.96,-82)) for x in (-38,-26,-13,13,26,38)]; f.ell(YE, 0, -85, 3); return f
@ding_
def schwibbogen():
    f = Fig(); g = Point(0,0).buffer(25, quad_segs=7).intersection(box(-30,-30,30,0)); f.geo('#cc9966', g.difference(Point(0,0).buffer(20, quad_segs=6)).union(box(-27,-3,27,0))); f.geo('#ffffcc', Point(0,0).buffer(20, quad_segs=6).intersection(box(-30,-30,30,-3)), o=False); f.poly(DB, (-14,-3),(-8,-16),(-2,-3), o=False); f.poly(DB, (4,-3),(4,-10),(8,-14),(12,-10),(12,-3), o=False); f.ell(DB, 1, -8, 1.8, o=False); f.rect(DB, 0, -7, 2.4, -3, o=False)
    [ (f.rect(WH, 26*math.cos(a)-1, 26*math.sin(a)-4, 26*math.cos(a)+1, 26*math.sin(a)), f.rot(YE, 26*math.cos(a), 26*math.sin(a)-6, 1.3, 2.3, 0)) for a in (math.radians(d) for d in (190,214,238,270,302,326,350))]; return f
@ding_
def laterne_(): f = Fig(); f.line(BK, 2.4, (0,0),(0,-46)); f.rect(BK, -4, -3, 4, 0); f.poly('#ffff99', (-4.6,-58),(4.6,-58),(3.4,-46),(-3.4,-46)); f.poly(BK, (-6,-58),(0,-64),(6,-58)); f.thin(.8, (0,-58),(0,-46)); return f
@ding_
def geschenke(): f = Fig(); g = Fig(); s = lambda c,x,y,k: f.add((lambda q: (setattr(q,'sh',[(c if a==6 else a,d) for a,d in q.sh]),q)[1])((lambda q: (ding(q,'geschenk',0,-5),q)[1])(Fig())), x, y, k); s('#3366cc',-9,-3,1.2); s(RD,6,-2,1); s(GN,-1,2,.8); s('#ff66cc',14,1,.7); return f
@ding_
def stiefel(): f = Fig(); f.geo(RD, Polygon([(-4,-20),(4,-20),(4,-7),(12,-6),(12,0),(-4,0)]).buffer(1)); f.rnd(WH, -6, -23, 6, -18, 1.4); f.ell('#cc9966', 1, -25, 2.8, 4); f.ell('#ff9900', -3, -24, 2.6); f.line(DG, 1.4, (4,-22),(7,-30)); return f
@ding_
def nussknacker(): f = Fig(); [f.rect(BK, x-2.4, -11, x+2.4, 0) for x in (-3.4,3.4)]; f.rect(WH, -6, -17, 6, -10); f.rect(RD, -7, -30, 7, -16); [f.line(RD, 3.4, (q*8,-28),(q*10,-17)) for q in (-1,1)]; [f.ell(YE, 0, -27+i*4, 1, o=False) for i in range(3)]; f.rect('#ffcc99', -6, -43, 6, -30); f.rect(WH, -5, -35, 5, -29); f.thin(.8, (-4,-36),(4,-36)); eye(f, -2.6, -39, 1); eye(f, 2.6, -39, 1); f.rect(BK, -7, -55, 7, -42); f.rect(YE, -7, -45, 7, -43, o=False); f.star(YE, 0, -50, 3.4, 1.5, o=False); return f
@ding_
def raeuchermann(): f = Fig(); f.poly(DG, (-8,0),(-5,-18),(5,-18),(8,0)); f.ell('#ffcc99', 0, -23, 5.4); f.geo(WH, Polygon([(-5,-23),(5,-23),(3,-15),(-3,-15)]).buffer(.4)); f.ell(BK, 0, -21.6, 1.3, o=False); eye(f, -2, -25, .7); eye(f, 2, -25, .7); f.rect(BR, -4.6, -34, 4.6, -27.6); f.ell(BR, 0, -27.8, 7, 1.3); f.line(LG, 2.2, (3,-31),(7,-37),(3,-42),(8,-48), o=False); f.line(DB, 1.4, (1,-20),(9,-16)); return f
@ding_
def gaensebraten(): f = Fig(); f.ell(LG, 0, -2, 18, 3.4); f.ell('#cc6600', -1, -8, 11, 7); f.line('#cc6600', 4, (6,-9),(14,-14)); f.ell(WH, 15, -15, 2); f.ell('#ff9933', -4, -11, 4, 2, o=False); [f.ell(GN, x, -3, 2.4, 1.7) for x in (-13,-8,10)]; return f
@ding_
def klavier_():
    f = Fig(); f.rect(DB, -19, -34, 19, 0); f.rect('#331a00', -16, -31, 16, -21, o=False); f.rect(DB, -21, -20, 21, -14); f.rect(WH, -18, -19, 18, -16, o=False); [f.rect(BK, -17+i*4, -19, -15.4+i*4, -17, o=False) for i in range(9)]; f.poly(WH, (-7,-22),(7,-22),(7,-31),(-7,-31),o=False); [f.thin(.6, (-5,-29+i*2),(5,-29+i*2)) for i in range(3)]; return f
@ding_
def kamin(): f = Fig(); f.rect('#cc6666', -23, -40, 23, 0); [f.thin(.7, (-23,-6-i*6),(23,-6-i*6), c='#ffcccc') for i in range(6)]; f.geo(BK, unary_union([box(-13,-18,13,0),affinity.scale(Point(0,-18).buffer(13),1,.6)]), o=False); f.add(D['feuer'](), 0, 0, .74); f.rect(BR, -27, -44, 27, -39); [ (f.rect(WH, x-1.4, -53, x+1.4, -44), f.rot(YE, x, -56, 1.5, 2.7, 0)) for x in (-21,21)]; [f.geo((RD,DG)[i%2], Polygon([(x-2,-38),(x+2,-38),(x+2,-31),(x+5,-30),(x+4,-27),(x-2,-28)]).buffer(.5)) for i,x in enumerate((-18,14))]; return f
@ding_
def ofen(): f = Fig(); f.rect(WH, -16, -26, 16, 0); f.rect(BK, -17, -28, 17, -25); f.rect(BK, -10, -18, 10, -5, o=False); f.rect('#ff9900', -8, -16, 8, -7, o=False); f.rect('#3366cc', -13, -37, -1, -28); f.ell('#3366cc', -7, -37, 6.6, 1.6); f.ell(RD, 8, -30, 6, 3); [f.thin(1.2, (x,-41),(x+2,-45),(x,-49), c=LG) for x in (-10,-5)]; return f
@ding_
def bett(): f = Fig(); f.rect(BR, -26, -28, -22, 0); f.rect(BR, 22, -20, 26, 0); f.rnd(WH, -22, -19, -8, -11, 3); f.ell('#ffcc99', -13, -18, 5); f.ell(DB, -14, -21, 5, 2.6, o=False); f.thin(.8, (-14,-17),(-12,-17)); f.thin(.8, (-11,-17),(-9.6,-17)); f.rnd(3, -10, -17, 22, -5, 3); [f.ell(5, x, -11, 1.8, o=False) for x in (-4,3,10,17)]; f.rect(BR, -24, -6, 24, -3); return f
@ding_
def regal(): f = Fig(); f.rect(BR, -16, -46, 16, 0); [f.rect('#331a00', -14, -44+i*15, 14, -32+i*15, o=False) for i in range(3)]; [f.rect((RD,YE,'#3399ff',DG,'#ff9900','#9966cc')[(i*5+j*3)%6], -13+j*3.6, -42+i*15+(j*7+i)%4, -10+j*3.6, -32+i*15, o=False) for i in range(3) for j in range(7)]; return f
@ding_
def schaukelpferd(): f = Fig(); f.line(RD, 2.4, *[(x, -4+4*math.cos(x/18)-4) for x in range(-20,21,5)]); f.add(D['pferd'](), 0, -3, .5); return f
@ding_
def eisenbahn(): f = Fig(); f.line(GY, 1.4, (-34,-.7),(24,-.7)); f.rect(3, -4, -12, 14, -4); f.rect(3, -6, -19, 3, -4); f.rect('#99ccff', -4, -17, 1, -12, o=False); f.rect(BK, 8, -18, 12, -12); [f.ell(BK, x, -3.4, 2.8) for x in (-2,5,12)]; [ (f.rect(c, x, -11, x+11, -4), f.ell(BK, x+3, -3, 2), f.ell(BK, x+8.6, -3, 2)) for x,c in ((-19,YE),(-32,DG))]; [f.ell(WH, 10+i*4, -22-i*4, 2.4+i) for i in range(3)]; return f
@ding_
def bettlermantel():                              # Bettler am Weg, nimmt den halben Mantel
    f = mensch('kniet','hose','kurz',None,None,0,bart=1); f.poly('#cc0000', (8,-22),(20,-24),(24,-12),(12,-6)); return f
def reiter(kl, hu, bart=0, ex=None, prop=None, ha='kurz', pose='reitet', hose='#666666'):
    def g():
        f = D['pferd'](); s = {1:1,9:9,2:2}; m = mensch(pose, kl, ha, hu, prop, extra=ex, bart=bart); mp = {1:'#ffcc99',9:'#cc9966',2:DB,3:3,4:hose,12:BK,5:5,6:BK}; k = Fig(); k.sh=[(mp.get(c,c),d) for c,d in m.sh]; k.sil=m.sil; f.add(k, -3, -20, .95); return f
    return g
D['martin'] = reiter('hose','roem',0,'umhang'); D['osterreiter'] = reiter('mantel','zylinder',0,None,None); D['osterreiter2'] = reiter('mantel','zylinder',1,None,'kreuzstab'); D['reiterin'] = reiter('hose','helm',0,None,None,'lang')
@ding_
def martinshorn(): f = Fig(); f.geo('#cc9933', Point(0,-4).buffer(6).difference(Point(0,-7).buffer(5.4)).buffer(.8)); [f.thin(.8, (x,-4+abs(x)*-.5),(x*1.2,1-abs(x)*.6), c='#ffffcc') for x in (-3,0,3)]; return f
@ding_
def taufbecken(): f = Fig(); f.poly(LG, (-8,0),(-4,-6),(-4,-18),(4,-18),(4,-6),(8,0)); f.geo(LG, Polygon([(-13,-26),(13,-26),(8,-17),(-8,-17)]).buffer(1)); f.ell('#66ccff', 0, -26, 12, 2.6); return f
@ding_
def altar():
    f = Fig(); f.rect(WH, -26, -22, 26, 0); f.rect(3, -9, -22, 9, 0, o=False); f.star(YE, 0, -11, 5, 2.2, 8, o=False); f.rect('#cc9966', -29, -25, 29, -22); f.line(YE, 2.4, (0,-25),(0,-52)); f.line(YE, 2.4, (-9,-43),(9,-43)); [ (f.rect(WH, x-1.6, -36, x+1.6, -25), f.rot(YE, x, -39, 1.7, 3, 0)) for x in (-19,19)]; g = Fig(); ding(g,'blumen',-10,-29); ding(g,'blumen',11,-29); f.add(g); return f
@ding_
def bergkreuz(): f = Fig(); f.rect(BR, -2.6, -58, 2.6, 0); f.rect(BR, -17, -46, 17, -41); f.thin(.8, (1.6,-57),(1.6,-1), c=DB); f.geo(GY, Polygon([(-13,0),(-9,-7),(0,-9),(9,-6),(13,0)]).buffer(1)); return f
@ding_
def erntekrone():
    f = Fig(); f.line(BR, 3, (0,0),(0,-58)); f.geo(YE, affinity.scale(Point(0,-26).buffer(27, quad_segs=6).difference(Point(0,-26).buffer(21, quad_segs=6)), 1, .4)); [f.line(c, 4.6, (q*24,-27),(q*21,-42),(q*11,-54),(0,-59)) for q,c in ((-1,YE),(1,'#ffcc66'))]; f.line(YE, 4.6, (-8,-20),(-6,-44),(0,-59)); f.line('#ffcc66', 4.6, (9,-20),(6,-44),(0,-59)); f.blob(YE, 0, -63, 6, 7, 7, .1, 2)
    [f.ell((RD,'#ff6600','#3399ff',WH)[i%4], 24*math.cos(a), -26+9.6*math.sin(a), 2.5) for i,a in ((i,i*.63) for i in range(10))]; [f.thin(1.6, (x,-20),(x+q*2,-4), c=c) for x,q,c in ((-16,-1,RD),(-5,-1,'#3399ff'),(6,1,GN),(17,1,RD))]; return f
@ding_
def windrad(): f = Fig(); f.line(BR, 1.4, (0,0),(0,-22)); [f.poly((RD,YE,'#3399ff',GN)[i], (0,-23),(9*math.cos(a),-23+9*math.sin(a)),(6*math.cos(a+.8),-23+6*math.sin(a+.8))) for i,a in ((i,i*1.571+.3) for i in range(4))]; return f
@ding_
def windmuehle(): f = Fig(); f.out=1.1; f.poly(WH, (-17,0),(-11,-50),(11,-50),(17,0)); f.geo(4, Point(0,-50).buffer(12).intersection(box(-20,-70,20,-50))); fenster(f, 0, -32, 6, 8); f.rnd(6, -5, -16, 5, 0, 1.4, o=False); [ (f.line(DB, 1.8, (0,-54),(38*math.cos(a),-54+38*math.sin(a))), f.poly('#ffffcc', *[(r*math.cos(a)+q*math.cos(a+1.57), -54+r*math.sin(a)+q*math.sin(a+1.57)) for r,q in ((9,0),(37,0),(37,8),(9,7))])) for a in (.5,2.07,3.64,5.21)]; f.ell(DB, 0, -54, 2.6); return f
@ding_
def steg(): f = Fig(); [f.line(DB, 2.6, (x,-6),(x,6)) for x in (-34,-12,12,34)]; f.poly('#cc9966', (-40,-9),(40,-9),(36,-3),(-44,-3)); [f.thin(.8, (x,-9),(x-3.4,-3), c=BR) for x in range(-34,38,8)]; return f
@ding_
def luftmatratze(): f = Fig(); m = mensch('liegt','bade','kurz'); f.rnd(3, -30, -6, 30, 1, 3); [f.thin(1, (x,-5.6),(x,.6), c=WH) for x in range(-22,28,9)]; f.add(m, 26, -4, .95); return f
@ding_
def handtuch(): f = Fig(); m = mensch('liegt','badeanzug','lang','stroh'); f.poly(4, (-32,-2),(-26,-9),(34,-9),(30,2),(-34,2)); f.add(m, 26, -2, .95); return f
@ding_
def bienenkorb(): f = Fig(); f.rect(BR, -12, -8, 12, -5); [f.line(BR, 2, (x,-5),(x,0)) for x in (-9,9)]; f.rnd(YE, -9, -26, 9, -8, 5); [f.thin(.9, (-9,-22+i*4.4),(9,-22+i*4.4), c='#cc9933') for i in range(3)]; f.ell(BK, 0, -11, 2.2, 1.6, o=False); return f
@ding_
def beet(): f = Fig(); f.out=.5; f.geo('#663300', affinity.scale(Point(0,-3).buffer(24),1,.2)); return f
@ding_
def salat(): f = Fig(); f.out=.5; f.blob('#99cc33', 0, -4, 6, 4.6, 7, .15, 2); f.blob('#ccff66', 0, -4.6, 3, 2.4, 6, .1, 3, o=False); return f
@ding_
def vogelscheuche(): f = Fig(); f.line(BR, 2.4, (0,0),(0,-44)); f.line(BR, 2.2, (-19,-33),(19,-33)); f.poly(3, (-16,-37),(16,-37),(17,-29),(8,-29),(9,-13),(-9,-13),(-8,-29),(-17,-29)); f.rect('#3399ff', -5, -24, 0, -19, o=False); [f.line(YE, 1.3, (q*17,-33),(q*23,-33+d)) for q in (-1,1) for d in (-4,0,4)]; f.ell('#ffcc99', 0, -44, 6.4); eye(f,-2.3,-45); eye(f,2.3,-45); f.thin(.8, (-3,-41.6),(0,-40.4),(3,-41.6)); f.ell('#cc9933', 0, -48.6, 10, 2); f.rnd('#cc9933', -5.4, -57, 5.4, -48, 2); f.line(YE, 1.3, (-5,-47),(-9,-42)); return f
@ding_
def buehne(): f = Fig(); f.rect(BR, -52, -12, 52, 0); [f.thin(1, (-52+i*13,-12),(-52+i*13,0), c=DB) for i in range(1,8)]; f.rect('#cc9966', -54, -15, 54, -11); return f
@ding_
def leiter(): f = Fig(); [f.line('#cc9966', 1.8, (x,0),(x+10,-46)) for x in (-5,5)]; [f.line('#cc9966', 1.5, (-4+i*1.5,-6-i*7),(6+i*1.5,-6-i*7)) for i in range(6)]; return f
@ding_
def eimer(): f = Fig(); f.geo(GY, Point(0,-9).buffer(6.6).difference(Point(0,-9).buffer(5.6)).intersection(box(-9,-20,9,-9))); f.poly(3, (-6,-9),(6,-9),(4.6,0),(-4.6,0)); f.ell(5, 0, -9, 5.4, 1.6); return f
@ding_
def wolke(): f = Fig(); f.out=0; f.blob(1, 0, -9, 30, 11, 8, .2, 6); return f
@ding_
def sonne(): f = Fig(); f.out=0; f.star('#ffcc00', 0, 0, 34, 23, 14, o=False); f.ell('#ffff33', 0, 0, 21, o=False); f.sil=[]; return f
@ding_
def mond(): f = Fig(); f.out=0; f.geo('#ffffcc', Point(0,0).buffer(17).difference(Point(8,-4).buffer(14)), o=False); return f
@ding_
def sternchen(): f = Fig(); f.out=0; f.star('#ffffcc', 0, 0, 3.4, 1.1, 4, o=False); return f
@ding_
def fisch_loch(): f = Fig(); f.out=.6; f.ell('#003366', 0, 0, 9, 3.4); return f
@ding_
def pfuetze(): f = Fig(); f.out=0; f.ell(1, 0, 0, 24, 7, o=False); f.ell(5, -2, -.6, 20, 5, o=False); return f
@ding_
def schein(): f = Fig(); f.out=0; f.ell(1, 0, 0, 40, 14, o=False); return f
@ding_
def pfingstkirchentaube():                        # Taube im Strahlenkranz
    f = Fig(); f.out=0; [f.poly('#ffff66', (6*math.cos(a-.12),6*math.sin(a-.12)),(44*math.cos(a),44*math.sin(a)),(6*math.cos(a+.12),6*math.sin(a+.12)), o=False) for a in (i*.3927 for i in range(16))]; f.ell('#ffffcc', 0, 0, 25, o=False); g = Fig(); t = D['taube'](); g.sh=[({1:WH}.get(c,c),d) for c,d in t.sh]; g.sil=t.sil; u = unary_union([z.buffer(.7) for z in g.sil]); k=Fig(); k.geo(INK, u, o=False); k.sh+=g.sh; f.add(k, 0, 14, 1.5); f.sil=[]; return f
@ding_
def flamme(): f = Fig(); f.out=0; f.poly('#ff6600', (0,-9),(3.4,-3),(2,0),(-2,0),(-3.4,-3), o=False); f.ell(YE, 0, -1.8, 1.3, 1.9, o=False); return f
@ding_
def schiff(): f = Fig(); f.out=1.1; [f.rect(WH, -34, -24, 30, -12)]; [f.rect('#66ccff', -30+i*10, -21, -23+i*10, -15, o=False) for i in range(6)]; f.rect(WH, -20, -34, 14, -24); [f.rect('#66ccff', -17+i*10, -31, -10+i*10, -26, o=False) for i in range(3)]; f.rect(RD, -4, -46, 5, -34); f.rect(BK, -4, -46, 5, -43, o=False); f.geo(4, Polygon([(-46,-12),(46,-12),(38,0),(-38,0)]).buffer(1)); f.line(WH, 1.6, (-45,-9),(44,-9), o=False); [f.ell(LG, 4+i*7, -50-i*5, 3.4+i) for i in range(3)]; return f
@ding_
def kapelle_noten(): f = Fig(); f.out=0; [ (f.ell(BK, x, y, 1.8, 1.4, o=False), f.thin(.9, (x+1.5,y),(x+1.5,y-8)), f.thin(1.2, (x+1.5,y-8),(x+5,y-6))) for x,y in ((0,0),(9,-7),(19,-2))]; return f
