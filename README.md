# Würfelglück für FreeGEOS

Das klassische Würfelspiel mit fünf Würfeln, drei Würfen und einem Spielblock,
für einen bis vier Spieler. Jeder Platz lässt sich auch mit dem Computer
besetzen. Die Würfel werden im Lederbecher geschüttelt und rollen räumlich
gerechnet, mit Licht und Schatten, über den Filz.

![Spiel in FreeGEOS](bilder/wuerfelglueck.gif)

| 1024 x 768, 256 Farben | VGA 640 x 480, 16 Farben |
|---|---|
| ![1024 x 768](bilder/spiel.png) | ![VGA](bilder/vga-16-farben.png) |

## Installation

`fertig/wuerfel.geo` in den Ordner `WORLD` kopieren und **Würfelglück** öffnen.
`wuerfelec.geo` ist die Fehlerprüf-Version.

## Bedienung

| Eingabe | Wirkung |
|---|---|
| Knopf *Würfeln*, Klick auf den Becher, Leertaste | würfeln |
| Klick auf einen Würfel, Tasten 1 bis 5 | festhalten / wieder freigeben |
| Klick in den Spielblock | Punkte eintragen |
| Pfeil auf / ab, Eingabe | Feld auswählen und eintragen |
| N, F2 | neues Spiel: Namen, Mensch oder Computer, Regeln |
| B | Bestenliste |
| V | volle Fenstergröße ein / aus |
| T | Töne ein / aus |
| F1 | Hilfe |

Ein angefangenes Spiel wird beim Beenden gesichert und beim nächsten Start
fortgesetzt.

## Regeln

| Feld | 13 Felder (klassisch) | 15 Felder (nordisch) |
|---|---|---|
| Einser bis Sechser | Summe dieser Augen | ebenso |
| Bonus ab 63 Punkten oben | 35 | 50 |
| Ein Paar, Zwei Paare | – | Summe der Paare |
| Dreierpasch, Viererpasch | alle Augen | nur die drei / vier gleichen |
| Full House | 25 | alle Augen |
| Kleine Straße | 30 (vier in Folge) | 15 (1 bis 5) |
| Große Straße | 40 (fünf in Folge) | 20 (2 bis 6) |
| Fünferpasch | 50 | 50 |
| Chance | alle Augen | alle Augen |

*Optionen*: Töne, mögliche Punkte zeigen, kurze Animation, fünf Würfelfarben,
16 oder viele Farben, Bestenliste löschen. Spielstand, Bestenliste und Mitspieler stehen in `USERDATA\WUERFEL.DAT`, die Optionen in `GEOS.INI` unter `[Wuerfelglueck]`.

## Hilfe

![Hilfe](bilder/hilfe.png)

`fertig/WUERFH.000` („Würfelglück Hilfe“) in den Ordner `USERDATA\HELP` kopieren. Die Hilfe öffnet
das Fragezeichen in der Titelleiste oder F1. Der Text steht in `hilfe/wuerfelglueck.txt`, daraus baut
`tools/hilfe.py` die Hilfedatei:

```
python3 tools/hilfe.py hilfe/wuerfelglueck.txt "Würfelglück Hilfe" fertig/WUERFH.000
```

## Quelltext

| Datei | Inhalt |
|---|---|
| `wuerfel.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – **hier anfangen** |
| `wglogik.goh` | Spielablauf: würfeln, festhalten, eintragen, Bewegung |
| `wgregel.goh` | Punkte je Feld, Zufall, Computergegner |
| `wgwuerf.goh` | die Würfel: drehen, beleuchten, zeichnen |
| `wgbild.goh` | der Tisch und was sich darauf geändert hat |
| `wgblock.goh` | Leiste, Knopf, Spielblock, Tafel |
| `wgmal.goh`, `wgasm.h` | Bilder im Speicher zusammensetzen |
| `wgton.goh` | Klänge |
| `wgsprite.goh` | Becher und Krone, erzeugt von `tools/make_sprites.py` |
| `wgicon.goh` | Programmsymbol, erzeugt von `tools/make_icon.py` |
| `datei.goh` | Datenblöcke in `USERDATA\WUERFEL.DAT`; in mehreren Programmen gleich |

Tafel und Meldungen benutzen die Systemschrift von GEOS (Berkeley), siehe
`Font()` in `wgblock.goh`.

Die Würfel sind keine fertigen Bilder: Jeder wird für jedes Bild neu gedreht und
aus Vielecken gezeichnet. Die Augenzahl steht vor dem Rollen fest; gerechnet wird
rückwärts, darum liegt der Würfel am Ende immer richtig. Ruht der Tisch, steht
auch der Zeitgeber, und das Spiel kostet keine Rechenzeit.

Der Computer rechnet in jedem Zug alle 462 Möglichkeiten durch, Würfel liegen zu
lassen, und kommt nach beiden Regeln im Schnitt auf knapp 230 Punkte.

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Kennung
`WUGL`, Hersteller-ID 16506.

## Bauen

```
copy Wuerfelglueck %LOCAL_ROOT%\Appl\Wuerfelglueck
cd %LOCAL_ROOT%\Appl\Wuerfelglueck
mkmf
pmake depend
pmake wuerfelec.geo
pmake wuerfel.geo
```

## Geprüft

In FreeGEOS (CI-latest, Dezember 2026) unter DOSBox: 1280 x 1024 und 1024 x 768
mit 256 Farben, 800 x 600 mit 64K Farben, VGA 640 x 480 mit 16 Farben. Beim
Rollen kommen bei 60 000 Zyklen 27 Bilder je Sekunde an (1024 x 768), bei
1280 x 1024 sind es 18. Auf dem Fehlerprüf-Kernel lief ein ganzes Spiel mit vier
Computergegnern durch. Animationen und Klänge sind auf einem Rechner mit Ton
geprüft.

## Änderungen

- 1.2.1: F1 öffnet die Hilfe jetzt über die Oberfläche, genau wie das Fragezeichen in der
  Titelleiste (vorher geschah nichts). Das Logo im Info-Fenster hat eine Endemarke; neue Zeile zur KI.
- 1.2: Spielstand, Bestenliste und Mitspieler stehen nicht mehr in der `GEOS.INI`, sondern in `USERDATA\WUERFEL.DAT`. Die
  `GEOS.INI` darf höchstens 25 000 Bytes groß werden, sonst startet FreeGEOS nicht.
  Alte Einträge ziehen beim ersten Start von selbst um.
- 1.1: Der Spielblock flackert nicht mehr. Statt der ganzen rechten Seite werden
  nur noch die Kästchen neu gezeichnet, deren Inhalt sich ändert; ein eben
  eingetragenes Feld leuchtet ruhig, statt zu blinken.

2026-27 © Johannes Möller, Syhra – Apache-Lizenz 2.0
