/***********************************************************************
 *
 *  PROJEKT:   Wuerfelglueck 1.2.1 fuer FreeGEOS
 *  DATEI:     wgasm.h  -  kleine Assembler-Funktionen fuer Watcom
 *
 *  Sie fuellen und kopieren Speicher wortweise. Beim Zusammensetzen der
 *  Bilder steckt fast die ganze Rechenzeit in diesen beiden. Dazu kommt
 *  Mul14, die Multiplikation fuer die Drehungen der Wuerfel.
 *
 ***********************************************************************/

/* n Bytes ab d fuellen: abwechselnd unteres und oberes Byte von pair */
extern void FillPair(byte *d, word pair, word n);
#pragma aux FillPair =          \
    "shr cx,1"                  \
    "rep stosw"                 \
    "adc cx,cx"                 \
    "rep stosb"                 \
    parm [es di] [ax] [cx]      \
    modify exact [cx di];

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

/* a * b / 16384, also mal einem Sinus aus wgwuerf.goh */
extern sword Mul14(sword a, sword b);
#pragma aux Mul14 =             \
    "imul dx"                   \
    "shl ax,1"                  \
    "rcl dx,1"                  \
    "shl ax,1"                  \
    "rcl dx,1"                  \
    parm [ax] [dx]              \
    value [dx]                  \
    modify exact [ax dx];
