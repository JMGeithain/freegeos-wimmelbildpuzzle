"""Menschen: eine Funktion, viele Haltungen, Kleider, Frisuren und Dinge in der Hand.
Farbplaetze: 1 Haut, 2 Haar, 3 Oberteil, 4 Hose/Rock, 5 Muetze/Schal, 6 Schuhe/Beiwerk"""
from zeichnen import *
SK, HA, TO, BO, AC, SH = 1, 2, 3, 4, 5, 6
WH, BK = '#ffffff', '#333333'

# Gelenke: hb = Hoehe der Huefte ueber dem Boden, Beine [(Knie),(Fuss)], Arme [(Ellbogen),(Hand)]
# Beine ab Huefte (x, y nach unten), Arme ab Schulter; lean = Schulter nach rechts versetzt
P = {
 'steht':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-6,8),(-6,16)], B=[(6,8),(6,16)]),
 'winkt':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-6,8),(-6,16)], B=[(8,-3),(11,-13)]),
 'jubelt':  dict(L=[(-4,10),(-5,22)], R=[(4,10),(5,22)], A=[(-8,-3),(-10,-13)], B=[(8,-3),(10,-13)]),
 'zeigt':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-7,7),(-4,13)], B=[(8,0),(16,-3)]),
 'geht':    dict(L=[(-2,11),(-8,20)], R=[(4,10),(6,22)], A=[(-6,7),(-9,13)], B=[(5,8),(9,13)], lean=1),
 'rennt':   dict(L=[(-5,8),(-14,11)], R=[(7,6),(9,18)], A=[(-8,4),(-12,-1)], B=[(7,6),(13,2)], lean=4, up=2),
 'traegt':  dict(L=[(-2,11),(-6,21)], R=[(3,10),(5,22)], A=[(-1,8),(8,10)], B=[(4,8),(11,10)]),
 'haelt':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-6,7),(1,9)], B=[(6,7),(2,9)]),
 'hebt':    dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-6,8),(-6,15)], B=[(7,4),(13,-1)]),
 'sitzt':   dict(hb=11, L=[(8,-1),(9,10)], R=[(10,0),(13,10)], A=[(-3,8),(5,10)], B=[(4,8),(9,8)]),
 'boden':   dict(hb=4, L=[(9,-5),(15,3)], R=[(10,-2),(18,3)], A=[(-6,7),(-8,13)], B=[(5,7),(11,7)], lean=-2),
 'kniet':   dict(hb=11, L=[(3,8),(-8,10)], R=[(6,7),(-4,11)], A=[(2,8),(11,10)], B=[(5,8),(13,12)], lean=4),
 'bueckt':  dict(L=[(-2,11),(-3,22)], R=[(3,11),(3,22)], A=[(4,8),(7,17)], B=[(6,8),(11,17)], lean=12, dip=5),
 'liegt':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-8,-3),(-5,-9)], B=[(6,8),(6,16)]),
 'tanzt':   dict(L=[(-5,10),(-3,22)], R=[(8,7),(13,14)], A=[(-9,-1),(-14,-8)], B=[(8,3),(14,-3)], lean=1),
 'gleitet': dict(L=[(-6,9),(-16,13)], R=[(4,10),(3,22)], A=[(-9,1),(-16,0)], B=[(8,2),(15,3)], lean=5),
 'faehrt':  dict(L=[(6,8),(-1,18)], R=[(9,6),(5,20)], A=[(-2,7),(-9,10)], B=[(8,6),(15,8)], lean=4),
 'faellt':  dict(hb=5, L=[(9,-7),(18,-12)], R=[(9,-2),(19,0)], A=[(-8,3),(-13,-4)], B=[(7,-3),(12,-10)], lean=-6),
 'rad':     dict(hb=25, L=[(9,7),(5,17)], R=[(8,4),(8,13)], A=[(5,7),(15,9)], B=[(7,7),(17,9)], lean=7),
 'reitet':  dict(hb=14, L=[(5,8),(3,17)], R=[(6,7),(5,17)], A=[(3,8),(12,9)], B=[(5,8),(13,8)]),
 'blaest':  dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(3,5),(9,-3)], B=[(7,4),(12,-3)]),
 'betet':   dict(L=[(-3,10),(-3,22)], R=[(3,10),(3,22)], A=[(-6,8),(0,4)], B=[(6,8),(1,4)]),
 'schwimmt':dict(hb=-6, L=[(0,1),(0,2)], R=[(1,1),(1,2)], A=[(-8,2),(-14,5)], B=[(8,2),(14,5)]),
 'zieht':   dict(L=[(-4,10),(-10,20)], R=[(5,9),(4,22)], A=[(-6,6),(-13,11)], B=[(5,8),(9,12)], lean=4),
 'schiebt': dict(L=[(-3,11),(-9,21)], R=[(4,10),(4,22)], A=[(3,6),(12,8)], B=[(5,6),(13,8)], lean=3),
}

def kopf(f, x, y, hair, hat, r=6.6, view='v', bart=0, lach=1):
    """Kopf mit Haar, Gesicht und Muetze; view v = von vorn, h = von hinten, s = zur Seite"""
    d = 1.8 if view == 's' else 0
    if hair in ('lang', 'zopf') and hat != 'tuch':
        if hair == 'lang': f.geo(HA, Polygon([(x-r*1.05,y-1),(x+r*1.05,y-1),(x+r*1.15,y+r*1.5),(x-r*1.15,y+r*1.5)]).buffer(.8))
        else:
            for q in (-1, 1): f.ell(HA, x+q*(r+1.6), y+3.4, 1.9, 4.2); f.ell(AC, x+q*(r+.8), y+.2, 1.3, o=False)
    if hair == 'dutt': f.ell(HA, x-d, y-r-1.4, 3, 2.7)
    f.ell(SK, x, y, r, r*1.02)
    if view != 'h':
        if hair == 'locken':
            for a in (190, 225, 270, 315, 350): f.ell(HA, x+math.cos(math.radians(a))*r*.86, y+math.sin(math.radians(a))*r*.86, 2.7)
        elif hair != 'glatze':
            t = [(x-r*1.02,y+1.2),(x-r*.98,y-r*.6),(x-r*.5,y-r*1.08),(x+r*.5,y-r*1.08),(x+r*.98,y-r*.6),(x+r*1.02,y+(0 if d else 1.2)),(x+r*.72,y-r*.34),(x-r*.1,y-r*.5),(x-r*.72,y-r*.3)]
            f.geo(HA, Polygon(t).buffer(.3))
        else: f.ell(HA, x-r*.95, y+.6, 1.5, 2.2, o=False); f.ell(HA, x+r*.95, y+.6, 1.5, 2.2, o=False)
        if bart: f.geo(HA if bart == 1 else WH, Polygon([(x-r*.9,y+1),(x-r*.35,y+2.2),(x+r*.35,y+2.2),(x+r*.9,y+1),(x+r*.65,y+r*1.05),(x,y+r*(1.3 if bart==1 else 1.75)),(x-r*.65,y+r*1.05)]).buffer(.3))
        for q in (-1, 1): f.ell(BK, x+q*2.3+d, y+.2, .85, 1.05, o=False)
        for q in (-1, 1): f.ell('#ff9999', x+q*4+d*.6, y+2.5, 1.2, .8, o=False)
        if lach == 2: f.ell('#993333', x+d, y+3.6, 1.5, 1.6, o=False)
        else: f.thin(.7, (x-1.7+d, y+3), (x+d, y+4), (x+1.7+d, y+3), c='#993333')
    else: f.ell(HA, x, y-.6, r*1.03, r*.98)
    c = AC
    if hat == 'muetze':
        f.geo(c, Polygon([(x-r*1.02,y-r*.35),(x-r*.85,y-r*1.1),(x,y-r*1.55),(x+r*.85,y-r*1.1),(x+r*1.02,y-r*.35)]).buffer(.4))
        f.rnd(WH, x-r*1.1, y-r*.62, x+r*1.1, y-r*.2, .8); f.ell(WH, x, y-r*1.65, 2.1)
    elif hat == 'hut': f.rnd(c, x-4.6, y-r*1.85, x+4.6, y-r*.6, 1.2); f.ell(c, x, y-r*.62, r*1.5, 1.7); f.rect(BK, x-4.5, y-r*.98, x+4.5, y-r*.76, o=False)
    elif hat == 'stroh': f.rnd('#ffcc66', x-4.6, y-r*1.7, x+4.6, y-r*.6, 2); f.ell('#ffcc66', x, y-r*.62, r*1.65, 1.9); f.rect(c, x-4.6, y-r*1, x+4.6, y-r*.76, o=False)
    elif hat == 'kappe': f.geo(c, Polygon([(x-r,y-r*.3),(x-r*.8,y-r*.95),(x,y-r*1.2),(x+r*.8,y-r*.95),(x+r,y-r*.3)]).buffer(.3)); f.ell(c, x+(5 if d else 0), y-r*.36, 5.5, 1.3)
    elif hat == 'helm': f.geo(c, Point(x,y-1.4).buffer(r*1.12).intersection(Polygon([(x-20,y-20),(x+20,y-20),(x+20,y-r*.25),(x-20,y-r*.25)]))); f.rect(WH, x-.8, y-r*1.3, x+.8, y-r*.3, o=False)
    elif hat == 'tuch': f.geo(c, Point(x,y).buffer(r*1.12).difference(Point(x+d*.6,y+1.3).buffer(r*.82))); f.poly(c, (x-3,y+r), (x+3,y+r), (x,y+r+3))
    elif hat == 'nikolaus':
        f.geo('#cc0000', Polygon([(x-r,y-r*.4),(x-r*.5,y-r*1.5),(x+r*.9,y-r*1.75),(x+r*1.5,y-r*.7),(x+r*.8,y-r*.95),(x+r,y-r*.4)]).buffer(.4)); f.rnd(WH, x-r*1.15, y-r*.7, x+r*1.15, y-r*.2, .9); f.ell(WH, x+r*1.55, y-r*.6, 2)
    elif hat == 'mitra': f.poly('#ffcc00', (x-r*.8,y-r*.4),(x-r*1,y-r*1.3),(x,y-r*2.5),(x+r*1,y-r*1.3),(x+r*.8,y-r*.4)); f.rect('#cc0000', x-.8, y-r*2, x+.8, y-r*.5, o=False); f.rect('#cc0000', x-3, y-r*1.4, x+3, y-r*1.15, o=False)
    elif hat == 'kranz':
        for i, a in enumerate((195, 220, 245, 270, 295, 320, 345)): f.ell(('#ff6699','#ffffff','#ffcc00')[i%3], x+math.cos(math.radians(a))*r*.98, y+math.sin(math.radians(a))*r*.98, 1.7)
    elif hat == 'zylinder': f.rect(BK, x-4.4, y-r*2.3, x+4.4, y-r*.6); f.ell(BK, x, y-r*.62, r*1.4, 1.5); f.rect('#cc0000', x-4.4, y-r*1.05, x+4.4, y-r*.75, o=False)
    elif hat == 'krone': f.poly('#ffcc00', (x-5,y-r*.5),(x-5.5,y-r*1.5),(x-2.5,y-r*1),(x,y-r*1.7),(x+2.5,y-r*1),(x+5.5,y-r*1.5),(x+5,y-r*.5))
    elif hat == 'heilig': f.geo('#ffcc00', Point(x,y-1).buffer(r*1.75).difference(Point(x,y-1).buffer(r*1.45)), o=False)
    elif hat == 'roem': f.geo('#cccc99', Point(x,y-1).buffer(r*1.1).intersection(Polygon([(x-20,y-20),(x+20,y-20),(x+20,y-r*.2),(x-20,y-r*.2)]))); f.geo('#cc0000', Point(x,y-3).buffer(r*1.35).difference(Point(x,y-1).buffer(r*1.12)).intersection(Polygon([(x-20,y-20),(x+20,y-20),(x+8,y-r*.6),(x-8,y-r*.6)])))

def ding(f, name, x, y):
    """Gegenstand in der Hand (x,y)"""
    if name == 'laterne': f.line('#996633', 1.2, (x,y), (x+8,y-9)); f.thin(.6, (x+8,y-9), (x+8,y-5)); f.ell(SH, x+8, y, 5); f.ell('#ffff99', x+8, y, 2.6, o=False); f.rect(BK, x+6.5, y-5.6, x+9.5, y-4.4, o=False)
    elif name == 'mondlaterne': f.line('#996633', 1.2, (x,y), (x+8,y-9)); f.geo('#ffcc33', Point(x+8,y).buffer(6.5).difference(Point(x+11,y-1.5).buffer(5.4)))
    elif name == 'sternlaterne': f.line('#996633', 1.2, (x,y), (x+8,y-10)); f.star('#ffcc33', x+8, y-1, 7, 3.2); f.ell('#ffff99', x+8, y-1, 2, o=False)
    elif name == 'korb': f.geo('#996633', Point(x,y+1).buffer(5).difference(Point(x,y+1).buffer(4)).intersection(Polygon([(x-9,y-9),(x+9,y-9),(x+9,y+2),(x-9,y+2)]))); f.poly('#cc9966', (x-6,y+2),(x+6,y+2),(x+4.5,y+8),(x-4.5,y+8)); f.thin(.7, (x-5,y+5),(x+5,y+5), c='#996633'); [f.ell(('#cc0000','#ffcc00','#3399cc')[i], x-3+3*i, y+1.5, 1.8, o=False) for i in range(3)]
    elif name == 'aepfel': f.poly('#cc9966', (x-6,y+1),(x+6,y+1),(x+4.5,y+8),(x-4.5,y+8)); [f.ell('#cc0000', x-3.6+2.4*i, y, 1.9) for i in range(4)]
    elif name == 'trompete': f.line('#ffcc00', 1.8, (x-3,y+1),(x+9,y-3)); f.poly('#ffcc00', (x+8,y-3.8),(x+14,y-8),(x+15.5,y-2),(x+9,y-1.8)); f.ell('#ffcc00', x+3, y+1.6, 2.4, 1.6)
    elif name == 'posaune': f.line('#ffcc00', 1.3, (x-4,y+1),(x+17,y+2)); f.line('#ffcc00', 1.3, (x+2,y-2),(x+17,y-1),(x+17,y+2)); f.poly('#ffcc00', (x+2,y-3),(x+9,y-9),(x+12,y-4),(x+4,y-1))
    elif name == 'tuba': f.rnd('#ffcc00', x-5, y-1, x+5, y+12, 3); f.poly('#ffcc00', (x-3,y+1),(x-1,y-7),(x+11,y-14),(x+11,y-5),(x+3,y+1)); f.ell('#cc9900', x, y+6, 2.4, 3.4, o=False)
    elif name == 'ballon': f.thin(.6, (x,y),(x+3,y-20), c='#666666'); f.ell(SH, x+3, y-28, 6.5, 8.2); f.ell(WH, x+.8, y-31, 1.5, 2.2, o=False)
    elif name == 'schirm': f.line(BK, 1.1, (x,y),(x,y-26)); f.geo(SH, Point(x,y-20).buffer(16).intersection(Polygon([(x-30,y-50),(x+30,y-50),(x+30,y-22),(x-30,y-22)]))); f.geo(WH, Polygon([(x-5,y-22),(x,y-35),(x+5,y-22)]), o=False)
    elif name == 'geschenk': f.rect(SH, x-6, y-6, x+6, y+5); f.rect('#ffcc00', x-1.1, y-6, x+1.1, y+5, o=False); f.ell('#ffcc00', x-2.4, y-7.4, 2.4, 1.6); f.ell('#ffcc00', x+2.4, y-7.4, 2.4, 1.6)
    elif name == 'buch': f.poly(WH, (x-6,y-3),(x,y-1.5),(x+6,y-3),(x+6,y+4),(x,y+5.5),(x-6,y+4)); f.thin(.8,(x,y-1.5),(x,y+5.5))
    elif name == 'bibel': f.rnd(BK, x-4, y-4, x+5, y+6, 1); f.rect('#ffcc00', x, y-2.4, x+1, y+4, o=False); f.rect('#ffcc00', x-1.7, y-.8, x+2.7, y+.2, o=False)
    elif name == 'eis': f.poly('#cc9933', (x-2.4,y-3),(x+2.4,y-3),(x,y+4)); f.ell('#ff99cc', x-1.3, y-4.6, 2.4); f.ell('#ffffcc', x+1.4, y-5, 2.3)
    elif name == 'krug': f.geo('#cccccc', Point(x+4,y-1).buffer(2.8).difference(Point(x+4,y-1).buffer(1.6))); f.rnd('#ffcc33', x-3, y-5, x+3.4, y+4, .8); f.ell(WH, x+.2, y-5.4, 3.7, 1.9)
    elif name == 'kerze': f.rect(WH, x-1.2, y-7, x+1.2, y+3); f.rot('#ffcc00', x, y-9.6, 1.5, 2.7, 0)
    elif name == 'blumen': f.poly('#339933', (x-1,y+4),(x+1,y+4),(x+4,y-5),(x-4,y-5)); [f.ell(c, x+dx, y+dy, 2.4) for c,dx,dy in (('#ff3333',-4,-5),('#ffcc00',0,-8),('#ff66cc',4,-5),(WH,0,-4))]
    elif name == 'besen': f.line('#996633', 1.4, (x+3,y-14),(x-2,y+18)); f.poly('#cc9933', (x-3.5,y+16),(x-.5,y+17),(x+1,y+26),(x-8,y+25))
    elif name == 'rechen': f.line('#996633', 1.4, (x-4,y-16),(x+5,y+19)); f.line('#996633', 1.4, (x-2,y+21),(x+12,y+18)); [f.line('#996633', 1, (x-1+i*3,y+21-i*.7),(x-.5+i*3,y+25-i*.7)) for i in range(5)]
    elif name == 'schaufel': f.line('#996633', 1.5, (x-3,y-12),(x+3,y+16)); f.poly('#999999', (x-1,y+15),(x+7,y+14),(x+8,y+23),(x+4,y+26),(x+.5,y+24))
    elif name == 'schneeball': f.ell(WH, x+1, y-2, 2.8)
    elif name == 'wanderstab': f.line('#996633', 1.4, (x+1,y-13),(x+3,y+18))
    elif name == 'hirtenstab': f.line('#996633', 1.5, (x,y+18),(x,y-22),(x+2,y-27),(x+6,y-27),(x+8,y-23))
    elif name == 'bischofsstab': f.line('#ffcc00', 1.6, (x,y+17),(x,y-26)); f.geo('#ffcc00', Point(x+4,y-29).buffer(5.2).difference(Point(x+4,y-29).buffer(3)))
    elif name == 'kreuzstab': f.line('#ffcc00', 1.6, (x,y+17),(x,y-34)); f.line('#ffcc00', 1.6, (x-6,y-27),(x+6,y-27))
    elif name == 'angel': f.line('#996633', 1.1, (x-3,y+4),(x+24,y-20)); f.thin(.5, (x+24,y-20),(x+27,y+14), c='#666666'); f.ell('#ff3333', x+27, y+15, 1.7, 2, o=False)
    elif name == 'brezel': f.geo('#996633', unary_union([Point(x+q,y-1).buffer(4).difference(Point(x+q,y-1).buffer(2.2)) for q in (-2.6,2.6)]))
    elif name == 'fahne': f.line('#996633', 1.4, (x,y+14),(x,y-30)); f.poly(SH, (x,y-30),(x+16,y-27),(x+13,y-22),(x+17,y-17),(x,y-16)); f.rect(WH, x+3, y-25, x+10, y-21, o=False)
    elif name == 'stern': f.line('#996633', 1.4, (x,y+14),(x,y-20)); f.star('#ffcc00', x, y-26, 8, 3.6, 8); f.ell('#ffff99', x, y-26, 2.6, o=False)
    elif name == 'geige': f.rot('#cc6600', x+2, y-7, 3.4, 6, 40); f.line(BK, 1.2, (x+4,y-10),(x+10,y-17)); f.thin(.8, (x-5,y-13),(x+10,y-3), c='#996633')
    elif name == 'gitarre': f.ell('#cc6600', x-2, y+2, 5.6, 5); f.ell('#cc6600', x+4, y-1, 4.4, 4); f.line('#663300', 1.7, (x+6,y-3),(x+18,y-10)); f.ell(BK, x+1.5, y+.4, 1.6, o=False)
    elif name == 'akkordeon': f.rect(SH, x-9, y-5, x-3, y+7); f.rect(SH, x+4, y-5, x+10, y+7); f.poly(WH, (x-3,y-4),(x+4,y-4),(x+4,y+6),(x-3,y+6)); [f.thin(.7, (x-2+i*1.8,y-4),(x-2+i*1.8,y+6)) for i in range(4)]
    elif name == 'torte': f.rect('#ffccdd', x-7, y-4, x+7, y+2); f.rect(WH, x-7, y-5.4, x+7, y-3, o=False); f.ell('#cccccc', x, y+3, 9.5, 1.4); [f.ell('#cc0000', x-5+i*3.3, y-6, 1.2) for i in range(4)]
    elif name == 'ei': f.rot(SH, x+1, y-3, 3.4, 4.4, 0); f.thin(1, (x-2,y-3),(x+4,y-3), c='#ffff66')
    elif name == 'pinsel': f.line('#996633', 1.3, (x,y+4),(x+4,y-6)); f.ell('#ff3333', x+4.6, y-7.4, 1.5, 2)
    elif name == 'fernrohr': f.line('#663300', 3, (x-4,y+1),(x+6,y-2)); f.line('#cc9900', 3.6, (x+6,y-2),(x+9,y-3))
    elif name == 'fotoapparat': f.rnd(BK, x-5, y-4, x+5, y+3, 1); f.ell('#99ccff', x, y-.4, 2, o=False); f.rect(BK, x-2, y-5.6, x+2, y-4)
    elif name == 'brot': f.ell('#cc9966', x, y-1, 7, 3.8); [f.thin(.9, (x-4+i*3.4,y-3),(x-2.6+i*3.4,y), c='#ffcc99') for i in range(3)]
    elif name == 'kuerbis': f.ell('#ff6600', x-3, y, 5, 5.4); f.ell('#ff6600', x+3, y, 5, 5.4); f.ell('#ff9933', x, y, 3.4, 5.4, o=False); f.line('#339933', 1.6, (x,y-5),(x+1.5,y-8))
    elif name == 'maien': f.line(WH, 1.6, (x,y+12),(x+2,y-18)); f.blob('#66cc33', x+2, y-22, 8, 11, seed=4)
    elif name == 'milch': f.rnd('#cccccc', x-3, y-1, x+3.4, y+9, 1); f.rect('#999999', x-1.6, y-3, x+2, y-.6)
    elif name == 'giess': f.rnd('#339966', x-4, y-1, x+4, y+7, 1); f.line('#339966', 1.5, (x+4,y+5),(x+11,y-1)); [f.thin(.7, (x+11+i*1.5,y+i),(x+12+i*2,y+9), c='#66ccff') for i in range(3)]
    elif name == 'wein': f.poly('#99ccff', (x-2.4,y-7),(x+2.4,y-7),(x+1.2,y-2.5),(x-1.2,y-2.5)); f.rect('#990033', x-1.8, y-5.4, x+1.8, y-3.2, o=False); f.thin(.9, (x,y-2.5),(x,y+1.4))
    elif name == 'mikro': f.line('#999999', 1.2, (x,y),(x,y+22)); f.ell(BK, x, y-2, 2)

def mensch(pose='steht', kleid='hose', hair='kurz', hat=None, prop=None, kind=0, view='v', bart=0, arm='lang', extra=None, lach=1, schal=0):
    """kind=1: Kind (kuerzere Glieder, grosser Kopf)"""
    f = Fig(); p = P[pose]; k = .72 if kind else 1
    hb = p.get('hb', 22)*(1 if pose in ('rad','schwimmt') else k)+p.get('up', 0)
    dip = p.get('dip', 0)*k; tl = 17*k; hy = -hb; sx = p.get('lean', 0)*k; sy = hy-tl+dip
    leg = lambda j, dx: [(dx, hy), (j[0][0]*k, hy+j[0][1]*k), (j[1][0]*k, hy+j[1][1]*k)]
    armj = lambda j, dx: [(sx+dx, sy+3), (sx+j[0][0]*k, sy+j[0][1]*k+1), (sx+j[1][0]*k, sy+j[1][1]*k+1)]
    winter = kleid in ('mantel', 'winter'); lw = 5.6*k+.3; aw = 4.8*k+.4
    skinleg = kleid in ('rock', 'kleid', 'kurz', 'bade', 'badeanzug'); lc = SK if skinleg else BO
    lg, rg = leg(p['L'], -2*k), leg(p['R'], 2*k); la, ra = armj(p['A'], -5*k), armj(p['B'], 5*k)
    lang = kleid in ('talar', 'engel', 'kutte', 'langkleid')
    swim = pose == 'schwimmt'
    sleeve = {'talar': BK, 'engel': WH, 'bade': SK, 'badeanzug': SK}.get(kleid, TO)
    shd = lambda c: c+8 if isinstance(c, int) and c < 8 else c
    def drawarm(a, far):
        c = shd(sleeve) if far else sleeve
        if arm == 'kurz' and c not in (SK, SK+8): f.line(shd(SK) if far else SK, aw-1, a[1], a[2]); f.line(c, aw+.4, a[0], a[1])
        else: f.line(c, aw, *a)
        f.ell(AC if winter else SK, *a[2], 2.5*k+.5)
    side = pose in ('geht','rennt','rad','zieht','schiebt','gleitet','sitzt','boden','kniet','reitet','bueckt','traegt','faehrt','blaest','faellt') and view != 'h'
    if extra == 'ranzen' or extra == 'rucksack': f.rnd(SH, sx-10*k, sy+1, sx-2, sy+14*k, 2)
    if extra == 'fluegel':
        for q in (-1, 1): f.poly(WH, (sx+q*2,sy+5),(sx+q*13,sy-7),(sx+q*18,sy+3),(sx+q*14,sy+12),(sx+q*7,sy+14))
    if extra == 'umhang': f.poly('#cc0000', (sx-5*k,sy),(sx+5*k,sy),(sx+7,hy+15*k),(sx-13*k,hy+17*k))
    if side: drawarm(la, True)
    if not swim and not lang:
        for j, far in ((lg, side), (rg, False)):
            f.line(shd(lc) if far else lc, lw-(.8 if skinleg else 0), *j)
            if kleid == 'kurz': f.line(shd(BO) if far else BO, lw+.8, j[0], ((j[0][0]+j[1][0])/2, (j[0][1]+j[1][1])/2), j[1])
            if kleid == 'bade': f.line(BO, lw+.4, j[0], ((j[0][0]+j[1][0]*2)/3, (j[0][1]+j[1][1]*2)/3))
            fx, fy = j[2]; dx = 2.2 if side or j is rg else -2.2
            if pose in ('kniet',): f.ell(SH, fx-1, fy, 2.4, 2.4)
            elif kleid in ('bade', 'badeanzug'): f.ell(SK, fx+dx*.6, fy, 3.2*k, 1.9)
            else: f.ell(SH, fx+dx*.7, fy, 4.2*k+.3, 2.5*k+.2)
    # Rumpf
    w1, w2 = 6.6*k+.4, 5.6*k+.6
    body = TO if kleid != 'bade' else SK
    if kleid in ('talar', 'engel', 'kutte', 'langkleid'):
        c = {'talar': BK, 'engel': WH, 'kutte': TO, 'langkleid': TO}[kleid]
        yb = -1 if hb > 12*k else hy+9*k
        if side and hb <= 12*k: f.geo(c, Polygon([(sx-w1,sy+2),(sx+w1,sy+2),(12*k,hy-3),(15*k,hy+9*k),(-6*k,hy+9*k)]).buffer(1.2))
        else: f.geo(c, Polygon([(sx-w1+1,sy+2),(sx+w1-1,sy+2),(10*k,yb),(-10*k,yb)]).buffer(1.2))
        if kleid == 'talar': f.poly(WH, (sx-2.4,sy+1),(sx+2.4,sy+1),(sx+3,sy+7),(sx+.3,sy+6),(sx-.3,sy+6),(sx-3,sy+7), o=False)
        elif kleid == 'engel': f.thin(1, (sx-5,sy+13*k),(sx+5,sy+13*k), c='#ffcc00')
        elif kleid == 'langkleid': f.poly(TO+8, (2,hy),(10*k,yb),(4*k,yb), o=False)
        else: f.thin(1.2, (sx-5*k,hy),(sx+5*k,hy), c='#ffcc99')
    elif swim: f.geo(body, Polygon([(sx-w1,sy+2),(sx+w1,sy+2),(w2,0),(-w2,0)]).buffer(1))
    else:
        low = 0
        f.geo(body, Polygon([(sx-w1+1,sy+2),(sx+w1-1,sy+2),(w2-1,hy+1),(-w2+1,hy+1)]).buffer(1.2))
        if kleid in ('mantel', 'kleid', 'rock'):
            c = BO if kleid == 'rock' else TO; h = 10*k
            if pose in ('sitzt','boden','rad','reitet','faellt'): f.geo(c, Polygon([(-w2,hy-4*k),(w2,hy-4*k),(rg[1][0]+2,rg[1][1]-3*k),(rg[1][0]+3,rg[1][1]+4*k),(-w2,hy+3*k)]).buffer(1))
            elif pose == 'kniet': f.geo(c, Polygon([(-w2,hy-4*k),(w2,hy-4*k),(8*k,-1),(-9*k,-1)]).buffer(.6))
            else: f.geo(c, Polygon([(-w2+1,hy-5*k),(w2-1,hy-5*k),(9*k,hy+h),(-9*k,hy+h)]).buffer(.8))
            if kleid == 'mantel':
                f.thin(.8, (sx*.6,sy+4),(0,hy+h-1)); [f.ell('#ffcc66', sx*.4+2, sy+7+i*5*k, .9, o=False) for i in range(3)]
            if kleid == 'rock' and pose != 'kniet': f.thin(1, (-w2,hy-5*k),(w2,hy-5*k), c=TO+8)
        elif kleid == 'latz': f.rect(BO, sx*.6-4*k, sy+7*k, sx*.6+4*k, hy+2, o=False); [f.line(BO, 1.4, (sx+q*3.4*k,sy+1),(sx*.6+q*3*k,sy+8*k), o=False) for q in (-1,1)]
        elif kleid == 'schuerze': f.geo(WH, Polygon([(sx-3*k,sy+5*k),(sx+3*k,sy+5*k),(6*k,hy+9*k),(-6*k,hy+9*k)]), o=False)
        elif kleid == 'anzug': f.poly(WH, (sx-2.4*k,sy+1),(sx+2.4*k,sy+1),(sx*.5,sy+9*k), o=False); f.poly('#cc0000', (sx-.9,sy+2),(sx+.9,sy+2),(sx*.6+.2,sy+8*k), o=False)
        elif kleid == 'streifen': [f.thin(1.5, (sx-w1+1,sy+4+i*4.4*k),(sx+w1-1,sy+4+i*4.4*k), c=WH) for i in range(3)]
        elif kleid == 'badeanzug': f.poly(SK, (sx-2.6*k,sy),(sx+2.6*k,sy),(sx,sy+4), o=False)
        elif kleid == 'bade': f.geo(BO, Polygon([(-w2,hy-1),(w2,hy-1),(w2,hy+2),(-w2,hy+2)]))
        elif kleid == 'winter': f.thin(.8, (sx,sy+3),(0,hy)); f.rect(TO+8, -w2, hy-1.6, w2, hy+.6, o=False)
    hx, hyy = sx*1.15, sy-5.6*k-(1.4 if kind else 0.6)
    if pose == 'bueckt': hx += 4
    if schal or winter: f.rnd(AC, sx-4.6*k-.6, sy-2.4, sx+4.6*k+.6, sy+2.2, 1.6); f.line(AC, 2.8*k, (sx-3*k,sy+1),(sx-4*k,sy+9*k))
    h2 = prop in ('buch', 'geschenk', 'torte', 'akkordeon', 'gitarre', 'brot', 'kuerbis', 'aepfel', 'tuba', 'bibel') 
    if h2: ding(f, prop, *(((la[2][0]+ra[2][0])/2, (la[2][1]+ra[2][1])/2)))
    if not side: drawarm(la, False)
    vw = view if view == 'h' else 's' if side else view
    if swim: vw = 's'
    if hat == 'heilig': kopf(f, hx, hyy, hair, hat, view=vw, bart=bart, lach=lach)
    else: kopf(f, hx, hyy, hair, hat, r=6.6 if not kind else 6.3, view=vw, bart=bart, lach=lach)
    if prop and not h2 and prop not in ('trompete', 'posaune'): ding(f, prop, *ra[2])
    drawarm(ra, False)
    if prop in ('trompete', 'posaune'): ding(f, prop, ra[2][0]-1, hyy+3.4)
    if extra == 'reifen': f.geo('#ff3333', LineString([(-11,0),(11,0)]).buffer(4)); [f.rect(WH, x-1.6, -4, x+1.6, 4, o=False) for x in (-9,0,9)]
    if extra == 'ski':
        for j in (lg, rg): f.line(AC, 1.7, (j[2][0]-17,j[2][1]+2),(j[2][0]+15,j[2][1]+2),(j[2][0]+19,j[2][1]-1))
        f.thin(1.1, ra[2], (ra[2][0]-13, 0)); 
    if extra == 'kufen':
        for j in (lg, rg): f.line('#cccccc', 1.2, (j[2][0]-4,j[2][1]+3.6),(j[2][0]+6,j[2][1]+3.6))
    if pose == 'liegt':                           # auf den Ruecken drehen
        from shapely import affinity
        g = Fig(); T = lambda q: (-q[1]-26*k, q[0]-6*k)
        for c, d in f.sh: g.sh.append((c, [[T(q) for q in z] for z in d]) if isinstance(d, list) else (c, (*T(d[:2]), d[3], d[2])))
        g.sil = [affinity.affine_transform(z, [0, -1, 1, 0, -26*k, -6*k]) for z in f.sil]; f = g
    return f
