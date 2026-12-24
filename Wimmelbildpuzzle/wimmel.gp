##############################################################################
#
#  PROJEKT:   Wimmelbildpuzzle 1.0 fuer FreeGEOS
#  DATEI:     wimmel.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     wimmel.app
longname "Wimmelbildpuzzle"

# Kennung WIPU mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "WIPU"
tokenid    16506

type   appl, process, single
class  WBProcessClass
appobj WBApp

heapspace 9000
stack     4000

library geos
library ui
library ansic
library sound

resource AppResource  ui-object
resource Interface    ui-object
# Das Spielfeld laeuft im UI-Thread; der Prozess-Thread spielt die Klaenge.
resource Content      ui-object
resource ICONRESOURCE ui-object
resource StringsUI    lmem read-only shared
resource NamenUI      lmem read-only shared
# Figuren und Bilder; die Zeilen zwischen den Marken schreibt
# tools/bilder.py selbst.
# >>> Bilder
resource Figuren0 lmem read-only shared
resource Figuren1 lmem read-only shared
resource Figuren2 lmem read-only shared
resource Figuren3 lmem read-only shared
resource Figuren4 lmem read-only shared
resource Figuren5 lmem read-only shared
resource Figuren6 lmem read-only shared
resource Figuren7 lmem read-only shared
resource Figuren8 lmem read-only shared
resource Figuren9 lmem read-only shared
resource Figuren10 lmem read-only shared
resource Figuren11 lmem read-only shared
resource Figuren12 lmem read-only shared
resource Figuren13 lmem read-only shared
resource Figuren14 lmem read-only shared
resource Figuren15 lmem read-only shared
resource Figuren16 lmem read-only shared
resource Figuren17 lmem read-only shared
resource Figuren18 lmem read-only shared
resource Figuren19 lmem read-only shared
resource Figuren20 lmem read-only shared
resource Figuren21 lmem read-only shared
resource Figuren22 lmem read-only shared
resource Figuren23 lmem read-only shared
resource Figuren24 lmem read-only shared
resource Figuren25 lmem read-only shared
resource Figuren26 lmem read-only shared
resource Figuren27 lmem read-only shared
resource Figuren28 lmem read-only shared
resource Figuren29 lmem read-only shared
resource Figuren30 lmem read-only shared
resource Figuren31 lmem read-only shared
resource Figuren32 lmem read-only shared
resource Figuren33 lmem read-only shared
resource Figuren34 lmem read-only shared
resource Figuren35 lmem read-only shared
resource Figuren36 lmem read-only shared
resource Figuren37 lmem read-only shared
resource Figuren38 lmem read-only shared
resource Figuren39 lmem read-only shared
resource Figuren40 lmem read-only shared
resource Figuren41 lmem read-only shared
resource Figuren42 lmem read-only shared
resource Figuren43 lmem read-only shared
resource Figuren44 lmem read-only shared
resource Figuren45 lmem read-only shared
resource Figuren46 lmem read-only shared
resource Figuren47 lmem read-only shared
resource Figuren48 lmem read-only shared
resource Figuren49 lmem read-only shared
resource Figuren50 lmem read-only shared
resource Figuren51 lmem read-only shared
resource Figuren52 lmem read-only shared
resource Figuren53 lmem read-only shared
resource Figuren54 lmem read-only shared
resource Figuren55 lmem read-only shared
resource Bild0 lmem read-only shared
resource Bild1 lmem read-only shared
resource Bild2 lmem read-only shared
resource Bild3 lmem read-only shared
resource Bild4 lmem read-only shared
resource Bild5 lmem read-only shared
resource Bild6 lmem read-only shared
resource Bild7 lmem read-only shared
resource Bild8 lmem read-only shared
resource Bild9 lmem read-only shared
resource Bild10 lmem read-only shared
resource Bild11 lmem read-only shared
# <<< Bilder
resource PaintCode    code read-only shared
resource TableCode    code read-only shared
resource HudCode      code read-only shared
resource GameCode     code read-only shared

export WBContentClass
export WBFieldClass
