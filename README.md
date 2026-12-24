# Wimmelbildpuzzle für FreeGEOS

Zwölf große Wimmelbilder durch das Jahr. Jedes füllt das ganze Fenster und ist
zugleich Puzzle (12 bis 150 Teile) und Suchbild.

![Ablauf in FreeGEOS](bilder/wimmelbildpuzzle.gif)

**Advent, Weihnachten, Winter, Ostern, Frühling, Himmelfahrt, Pfingsten, Sommer,
Kirchweih, Erntedank, Herbst, Martinstag**

![Alle Bilder](bilder/alle.jpg)

| Puzzle | Suchbild |
|---|---|
| ![Puzzle](bilder/puzzle.png) | ![Suchbild](bilder/suchbild.png) |

## Installation

`fertig/wimmel.geo` in den Ordner `WORLD` kopieren und **Wimmelbildpuzzle**
öffnen. `wimmelec.geo` ist die Fehlerprüf-Version.

## Bedienung

Unten in der Bildauswahl *Puzzle* (mit Anzahl der Teile) oder *Suchbild*
einstellen, dann ein Bild anklicken.

| Eingabe | Wirkung |
|---|---|
| Teil ziehen | legen; am richtigen Platz rastet es ein |
| Klick beim Suchbild | auf die Figur, die oben links gezeigt wird |
| L, Leertaste, *Vorlage* | das fertige Bild zeigen |
| H, *Tipp* | ein Teil fliegt an seinen Platz, ein Ring zeigt die Figur |
| B, Esc, *Bilder* | Bildauswahl; *Weiterpuzzeln* führt zurück |
| Pfeiltasten, Eingabe | Bild auswählen |
| V / T | volle Fenstergröße / Töne |

Neue Teile kommen nach, sobald welche liegen. Wie viele zugleich lose auf dem
Tisch sind (6, 12, 24, alle), ob die Vorlage blass durchscheint und ob die
Randteile zuerst kommen, steht unter *Optionen*. Ein Stern in der Auswahl steht
für ein gelöstes Puzzle, ein roter Ring für ein gelöstes Suchbild.

Ein angefangenes Puzzle wird beim Beenden gesichert und beim nächsten Start
fortgesetzt (`GEOS.INI`, Abschnitt `[Wimmelbildpuzzle]`).

## Quelltext

| Datei | Inhalt |
|---|---|
| `wimmel.goc` | Klassen, Menüs, Dialoge, Zustand, Nachrichten – **hier anfangen** |
| `wbspiel.goh` | Spielablauf: Aufteilung, Puzzle, Suchbild, Sichern |
| `wbleiste.goh` | Leiste, Knöpfe, Bildauswahl |
| `wbteil.goh` | Form der Teile, Zusammensetzen des Tisches |
| `wbbild.goh` | das fertige Bild im Speicher |
| `wbmal.goh`, `wbasm.h` | Zeichenwerk: aus Figuren werden Bilder |
| `wbton.goh` | Klänge |
| `wbdaten.goh` | Figuren und Bilder, erzeugt von `tools/bilder.py` |
| `wbicon.goh` | Programmsymbol, erzeugt von `tools/make_icon.py` |

Die Bilder sind nicht als Pixel gespeichert. Ein Bild ist eine Liste von rund 200
bis 350 Figuren mit Platz, Größe und Farben; eine Figur besteht aus Vielecken und
Ellipsen. Erst das Programm malt daraus das Bild, mit geglätteten Rändern und
passend zum Fenster. Darum ist es in jeder Auflösung scharf, alle zwölf Bilder
brauchen zusammen keine 500 KB, und das Suchbild weiß, wo jede Figur steht.

Alle Texte liegen in Ressourcen und lassen sich im ResEdit übersetzen. Kennung
`WIPU`, Hersteller-ID 16506.

### Bilder ändern

`tools/bilder.py` stellt die Bilder zusammen, `tools/leute.py` zeichnet die
Menschen, `tools/dinge.py` alles andere (Python mit `shapely`; `numpy` und
`pillow` für Symbol und Prüfung).

```
python3 tools/bilder.py                              Daten neu erzeugen
gcc -O2 -w -o bau/vorschau tools/vorschau.c          Vorschau, gleiches Zeichenwerk
bau/vorschau bau/symbole.bin bau/ostern.bin 1280 880 ostern.ppm
python3 tools/pruefe_suche.py                        Sind alle Suchfiguren zu sehen?
```

## Bauen

```
copy Wimmelbildpuzzle %LOCAL_ROOT%\Appl\Wimmelbildpuzzle
cd %LOCAL_ROOT%\Appl\Wimmelbildpuzzle
mkmf
pmake depend
pmake wimmelec.geo
pmake wimmel.geo
```

## Geprüft

In FreeGEOS (CI-latest, Dezember 2026) unter DOSBox 0.74 mit 60 000 Zyklen:
1024 x 768 und 800 x 600 mit 64K Farben, 1280 x 1024 mit 256 Farben, VGA 640 x 480
mit 16 Farben. Ein großes Bild entsteht bei 1024 x 768 in etwa 1,4 Sekunden. Auf
dem Fehlerprüf-Kernel: Bildauswahl, Puzzle mit 96 Teilen, Tipp, Vorlage,
Fenstergröße ändern, Beenden und Fortsetzen. Noch nicht angehört: die Klänge
(Testrechner ohne Ton).

2026 © Johannes Möller, Syhra – Apache-Lizenz 2.0
