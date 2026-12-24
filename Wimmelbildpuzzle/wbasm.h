/***********************************************************************
 *
 *  PROJEKT:   Wimmelbildpuzzle 1.0 fuer FreeGEOS
 *  DATEI:     wbasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  Speicher fuellen und kopieren sowie die beiden Rechnungen, die beim
 *  Zeichnen der Bilder am haeufigsten vorkommen. Die 32-Bit-Register
 *  EAX bis EDX sichert FreeGEOS beim Wechsel zwischen Threads.
 *
 ***********************************************************************/

/* n Bytes ab d mit v fuellen */
extern void FillBytes(byte *d, byte v, word n);
#pragma aux FillBytes =         \
    "mov ah,al"                 \
    "shr cx,1"                  \
    "rep stosw"                 \
    "adc cx,cx"                 \
    "rep stosb"                 \
    parm [es di] [al] [cx]      \
    modify exact [ax cx di];

/* n Bytes von s nach d kopieren, vorwaerts */
extern void CopyFwd(byte *d, const byte *s, word n);
#pragma aux CopyFwd =           \
    "push ds"                   \
    "mov ds,dx"                 \
    "shr cx,1"                  \
    "rep movsw"                 \
    "adc cx,cx"                 \
    "rep movsb"                 \
    "pop ds"                    \
    parm [es di] [dx si] [cx]   \
    modify exact [cx si di];

/* n Bytes ab d durch die Farbtabelle t (256 Bytes) schicken */
extern void MapBytes(byte *d, const byte *t, word n);
#pragma aux MapBytes =          \
    "push ds"                   \
    "mov ds,dx"                 \
    "l1: mov al,es:[di]"        \
    "xlatb"                     \
    "stosb"                     \
    "dec cx"                    \
    "jnz l1"                    \
    "pop ds"                    \
    parm [es di] [dx bx] [cx]   \
    modify exact [ax cx di];

/* Wie viele Nullen stehen ab d hintereinander? Hoechstens n (n > 0) */
extern word CountZero(const byte *d, word n);
#pragma aux CountZero =         \
    "xor al,al"                 \
    "mov dx,cx"                 \
    "repe scasb"                \
    "je l1"                     \
    "inc cx"                    \
    "l1: sub dx,cx"             \
    parm [es di] [cx]           \
    value [dx]                  \
    modify exact [ax cx dx di];

/* a * b / 64 */
extern sword Mul6(sword a, sword b);
#pragma aux Mul6 =              \
    "imul dx"                   \
    "shl ax,1"                  \
    "rcl dx,1"                  \
    "shl ax,1"                  \
    "rcl dx,1"                  \
    "mov al,ah"                 \
    "mov ah,dl"                 \
    parm [ax] [dx]              \
    value [ax]                  \
    modify exact [ax dx];

/* Steigung einer Kante: d * 65536 / n, n > 0 */
extern sdword Slope(sword d, sword n);
#pragma aux Slope =             \
    ".386"                      \
    "shl eax,16"                \
    "movsx ecx,cx"              \
    "cdq"                       \
    "idiv ecx"                  \
    "mov edx,eax"               \
    "shr edx,16"                \
    parm [ax] [cx]              \
    value [dx ax]               \
    modify exact [ax cx dx];
