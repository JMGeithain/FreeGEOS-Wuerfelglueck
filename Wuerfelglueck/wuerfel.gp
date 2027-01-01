##############################################################################
#
#  PROJEKT:   Wuerfelglueck 1.2.1 fuer FreeGEOS
#  DATEI:     wuerfel.gp  -  Geode-Parameter fuer den GLUE-Linker
#
##############################################################################

name     wuerfel.app
longname "W\237rfelgl\237ck"

# Kennung WUGL mit eigener Hersteller-ID 16506 (Programm und Icon)
tokenchars "WUGL"
tokenid    16506

type   appl, process, single
class  WGProcessClass
appobj WGApp

heapspace 6000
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
# Bilder, erzeugt von tools/make_sprites.py (Namen siehe wgsprite.goh).
# Die Zeilen zwischen den Marken schreibt das Werkzeug selbst.
# >>> Bilder
resource SprA20       lmem read-only shared
resource SprA21       lmem read-only shared
resource SprA22       lmem read-only shared
resource SprA30       lmem read-only shared
resource SprA31       lmem read-only shared
resource SprA32       lmem read-only shared
resource SprA33       lmem read-only shared
resource SprA34       lmem read-only shared
resource SprA35       lmem read-only shared
resource SprA40       lmem read-only shared
resource SprA41       lmem read-only shared
resource SprA42       lmem read-only shared
resource SprA43       lmem read-only shared
resource SprA44       lmem read-only shared
resource SprA45       lmem read-only shared
resource SprB20       lmem read-only shared
resource SprB30       lmem read-only shared
resource SprB31       lmem read-only shared
resource SprB40       lmem read-only shared
resource SprB41       lmem read-only shared
# <<< Bilder
resource RuleCode     code read-only shared
resource DiceCode     code read-only shared
resource DrawCode     code read-only shared
resource HudCode      code read-only shared
resource LogicCode    code read-only shared
resource DatCode      code read-only shared

export WGContentClass
export WGFieldClass
