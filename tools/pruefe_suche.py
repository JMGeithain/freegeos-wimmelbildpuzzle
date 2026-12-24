"""Prueft, ob jede gesuchte Figur im Bild gut zu sehen ist: malt jedes Bild
mit und ohne die Figur und vergleicht. Vorher uebersetzen:
    gcc -O2 -w -o bau/vorschau tools/vorschau.c"""
import struct, subprocess, sys
import numpy as np
from pathlib import Path
from bilder import *
bau = Path(__file__).resolve().parent.parent/'bau'
def malen(roh):
    (bau/'t.bin').write_bytes(roh); subprocess.run([bau/'vorschau', bau/'symbole.bin', bau/'t.bin', '1280','880',bau/'t.ppm'], check=True)
    return np.frombuffer((bau/'t.ppm').read_bytes()[16:], np.uint8)[:1280*880*3].reshape(880,1280,3)
B = alle(); blob, fs = symbole(); (bau/'symbole.bin').write_bytes(blob); schlecht = 0
for b in B:
    d = b.bytes(); ng, no = struct.unpack('<HH', d[:4]); o0 = 4+10*ng; voll = malen(d)
    obs = [d[o0+14*i:o0+14*i+14] for i in range(no)]
    for i, o in enumerate(obs):
        f = o[7] >> 4
        if not f: continue
        ohne = malen(struct.pack('<HH', ng, no-1)+d[4:o0]+b''.join(obs[:i]+obs[i+1:])); allein = malen(struct.pack('<HH', ng, 1)+d[4:o0]+o); leer = malen(struct.pack('<HH', ng, 0)+d[4:o0])
        a, v = (allein != leer).any(2).sum(), (voll != ohne).any(2).sum()
        if v < .6*a or v < 150: schlecht += 1; print(b.titel, b.such[f-1], 'sichtbar', v, 'von', a, struct.unpack('<hh', o[2:6]))
print('schlecht:', schlecht)
