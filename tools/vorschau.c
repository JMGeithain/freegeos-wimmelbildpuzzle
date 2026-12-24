/* Vorschau auf dem PC: malt ein Bild mit demselben Zeichenwerk wie das
 * Spiel.  vorschau symbole.bin bild.bin breite hoehe ausgabe.ppm [zeilen] */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
typedef unsigned char byte; typedef signed char sbyte; typedef unsigned short word;
typedef short sword; typedef unsigned dword; typedef int sdword; typedef int Boolean;
#define TRUE 1
#define FALSE 0
static void FillBytes(byte *d, byte v, word n) { memset(d, v, n); }
static void CopyFwd(byte *d, const byte *s, word n) { while (n--) *d++ = *s++; }
static word CountZero(const byte *d, word n) { word k = 0; while (k < n && !d[k]) k++; return k; }
static sword Mul6(sword a, sword b) { return (sword) (((int) a * b) >> 6); }
static sdword Slope(sword d, sword n) { return (sdword) ((long long) d * 65536 / n); }
#include "../Wimmelbildpuzzle/wbmal.goh"
static byte *load(const char *n, long *len) {
    FILE *f = fopen(n, "rb"); fseek(f, 0, SEEK_END); long l = ftell(f); rewind(f);
    byte *b = malloc(l + 8); if (fread(b, 1, l, f) != l) exit(1); fclose(f); if (len) *len = l; return b;
}
int main(int c, char **v) {
    byte *sy = load(v[1], 0), *pi = load(v[2], 0); int w = atoi(v[3]), h = atoi(v[4]), y, i, st = c > 6 ? atoi(v[6]) : 32;
    byte *im = calloc(w * (h + 40), 1); dword *off = (dword *) sy;
    word ng = ((word *) pi)[0], no = ((word *) pi)[1]; Grad *g = (Grad *) (pi + 4); Obj *o = (Obj *) (g + ng);
    InitColors(); tg.w = w; tg.sw = w; tg.sh = h;
    for (y = 0; y < h; y += st) {
        tg.p = im + y * w; tg.t = y; tg.b = y + st > h ? h : y + st;
        DrawGrads(g, ng);
        for (i = 0; i < no; i++) if (PlaceObj(&o[i], sy + off[o[i].sym])) DrawObj(&o[i], sy + off[o[i].sym]);
    }
    FILE *f = fopen(v[5], "wb"); fprintf(f, "P6\n%d %d\n255\n", w, h);
    for (i = 0; i < w * h; i++) { fputc(palR[im[i]], f); fputc(palG[im[i]], f); fputc(palB[im[i]], f); }
    fclose(f); return 0;
}
