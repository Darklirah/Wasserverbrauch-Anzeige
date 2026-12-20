# Dreieck-Ständer für das Guition 480 × 480

Tischständer für den flachen Vorderteil des Guition ESP32-S3-4848S040, als Dreieck gebaut. Im hinteren Schenkel sitzt ein 40-mm-Lautsprecher
in einer geschlossenen Bassreflex-Kammer. Ein Cover über der ganzen Rückseite hält
den Lautsprecher fest.

**Stand 19.12.2026: Neubau in build123d mit Sensor, neuer Lautsprecherdichtung und Kabelstopfen. Testmodell gedruckt: Lautsprechersitz und Sensortasche passen. Der Federarm am Sensor brach ab, ihn ersetzt ein TPU-Riegel (noch nicht gedruckt).**
Die Bilder zeigen noch den Stand vom 13.12. Einige Maße sind
geschätzt, siehe „Vor dem Druck nachmessen“.

![vorn](Bilder/p_vorn.png) ![hinten](Bilder/p_hinten.png) ![hinten ohne Cover](Bilder/p_hinten_ohne_cover.png)

## Aktuelles Modell (build123d)

| Datei | Zweck |
|---|---|
| `build123d/guition480.py` | das aktuelle Modell; Maße oben in der Tabelle `P`, Sensormaße darunter. `--bestand` baut den Stand vom 13.12. |
| `build123d/pruefen_exportieren.py` | prüft Überschneidungen und Überhänge; mit `--export` schreibt es alle STEP in Drucklage |
| `build123d/kammer_messen.py` | misst das Luftvolumen der Kammer |
| `build123d/sensor_pruefen.py` | prüft den Sensorsitz; mit `--zeigen` im Viewer (`CAD-build123d/Viewer-starten.cmd`) |

Alte Druckteile liegen in `Druckteile/alt_2026-12-13/`.

**Gesamtmodell:** `Gehäuse_assembly.step` (alle Teile in Einbaulage, benannt und farbig, mit Display, Lautsprecher und SHT3x; nicht zum Drucken). Neu erzeugen nach Änderungen: `py build123d/bauteile.py`.

## Eckdaten

| Punkt | Wert |
|---|---|
| Außenmaße | 93 B × 91 T × 94 H mm |
| Neigung Display | 20° gegen die Senkrechte |
| Display-Sitz | von vorn ganz eingepresst, Glas flächenbündig mit der Front. Tasche 86,9 mm (0,2 mm Luft je Seite), Eckradius 3 mm (`R_TASCHE`). 12 Quetschrippen, vorn 0,4 mm Luft als Einführhilfe, am Boden 0,23 mm Presssitz |
| Hinter dem Display | 2,5 mm Anschlagkante, dahinter 5 mm Freiraum für Bauteile und Stecker; oben hinten abgeschrägt (am oberen Rand nur ca. 2 mm tief), damit zur Rückseite 2 mm Wand bleiben (`FREIRAUM_WAND`) |
| USB-C | geschlossenes Langloch 14 × 9 mm in der rechten Seitenwand, Mitte 7,8 mm hinter der Front und 35 mm über der Geräteunterkante (gemessen); Kabel erst nach dem Einsetzen einstecken |
| Display herausnehmen | keine Griffmulde (auf Wunsch entfernt); mit einem kleinen Saugheber oder einem Kunststoff-Hebelwerkzeug an der 0,8-mm-Einführfase |
| Seitenmulden | 8 mm tief, geschlossen, Wände 30° geschrägt (`FENSTER_SCHRAEGE`), Ecken R 4. Links vorn 10,8 mm kürzer (`MULDE_LINKS_VERSATZ`), dort sitzt der Sensor |
| Kanten | Seitenkanten R 1,2; Muldenränder Fase 0,5; USB-Loch R 0,5 |
| Lautsprecher | Ø 40 × 20 mm im hinteren Schenkel, strahlt nach hinten oben. Ausbuchtung 25 mm breit **unten** für die Lötanschlüsse. TPU-Dichtung mit Kragen umschließt den Rand, Kabelkerbe 3 mm unten |
| Cover | über die ganze Rückseite, 3 mm dick (Gitter 2 mm, 2 mm Luft zur Membran), 61 Löcher Ø 2,8 nur vor dem Lautsprecher. Ein Druckring drückt den Korbrand auf die Dichtrippe der TPU-Dichtung; der Kragen wird nicht gepresst |
| Rastnasen Cover | 7 Stück: 3 am Lautsprecher (8 × 1,6 × 8 mm), 4 an den Seiten (8 × 1,4 × 7 mm), Wulst 0,4 mm Hinterschnitt |
| Cover abnehmen | Griffkerbe unten mittig |
| Kammer | ca. 124 cm³ netto |
| Bassreflex | Kanal 13 × 6,5 × 34,5 mm in der Ecke aus Frontinnenwand und Seitenwand, freies Ende auf einer Rippe, Austritt durch den Boden; rechnerisch ca. 220 Hz |
| Kabelweg | Schlitz 8 × 5 mm vom Freiraum hinter dem Display in die Kammer, verschlossen mit dem TPU-Kabelstopfen (Kabel ca. 1 × 2 mm) |
| Sensor SHT31 | links innen, Platine 10,5 × 13 mm wird vor dem Display von vorn eingeschoben, davor klemmt der TPU-Sensorriegel, das Display sichert ihn. Außen vier Schlitze 1,2 × 5,6 mm |
| Masse | Ständer ca. 123 g (75 % Füllung), Cover ca. 32 g, gesamt ca. 295 g |
| Kippen | erst ab ca. 225 g Druck oben am Bildschirm |

## Druckteile (`Druckteile/`)

| Datei | Material | Hinweise |
|---|---|---|
| `Staender.step` | PETG (oder PLA) | Liegt richtig: **Rückseite aufs Bett**, Display-Seite schräg nach oben. **Stützen nur an zwei Stellen:** am Lautsprecherring (Absatz der Lautsprechertasche) und in der Griffkerbe zum Abheben des Covers. Die Löcher für die Rastnasen brauchen **keine** Stützen, auch sonst sind keine nötig (im Slicer von Hand setzen, nicht automatisch). Alle großen Wände stehen 43–63° zum Bett. Die Front zeigt dadurch leichte Schichtstufen. Mind. 4 Wände, damit die Kammer dicht wird. |
| `Cover.step` | PETG | Liegt richtig: Sichtseite aufs Bett, Rastnasen nach oben. Die obere Rundung hat nur noch R 2,5 (`R_HINTEN_OBEN`), damit sie ohne Stützen sauber druckt. |
| `Dichtung_LS_TPU.step` | TPU 85A (oder 95A) | flacher Ring aufs Bett, Kragen nach oben. 0,2 mm Luft je Seite, flacher Teil 0,5 mm plus Dichtrippe 0,5 mm (gedruckt, passt) |
| `Kabelstopfen_TPU.step` | TPU 85A (oder 95A) | Flansch aufs Bett. Block leicht keilförmig, zur Kammer hin 0,4 mm je Seite schmaler. Für einen weichen Stopfen 2 Wände und 10–15 % Infill. Ist der 0,3-mm-Schlitz zugelaufen, mit dem Messer nachschneiden |
| `Sensorriegel_TPU.step` | TPU 85A (oder 95A) | 3,8 × 11,4 × 3,4 mm. Querstück keilförmig, zur Platine hin 0,4 mm je Seite schmaler. Querstück aufs Bett, Zähne nach oben; langsam drucken, am besten gleich 2–3 Stück |
| `Fuss_TPU.step` | TPU 85A (oder 95A) | Ø 10 × 3,8 mm, **4 Stück**. Klebefläche aufs Bett, Fase oben, keine Stützen |

**Für den Gesamtdruck zwei Sammeldateien:** `Druck_PETG_Gehaeuse_und_Cover.step` (Ständer + Cover, 194 × 108 mm, 79 mm hoch) und `Druck_TPU_Teile.step`
(Dichtung, Kabelstopfen, Sensorriegel, vier Füße, 146 × 43 mm). Die Teile liegen darin als getrennte Körper in Drucklage.

Alle Teile liegen als `.step` in Drucklage vor (keine STL); Slicer wie Prusa, Orca
oder Bambu laden STEP direkt.

## Prüfkörper (vor dem großen Druck)

Die Prüfkörper sind direkt aus Ständer und Cover herausgeschnitten (eigene Körper
`Probe_…` im Modell). Sie haben also exakt die Geometrie der echten Teile und folgen
jeder Parameteränderung. **Die Dateien sind seit 20.12.2026 gelöscht (nur Tests).** Bei Bedarf neu erzeugen:
`build123d/pruefen_exportieren.py --export --proben` (alle außer `Probe_Display`, die liegt nur noch im Gitea-Verlauf).

![Prüfkörper](Bilder/probe_vorn.png) ![LS-Sitz](Bilder/probe_ls_sitz.png) ![LS-Cover](Bilder/probe_ls_cover.png)

| Datei | ca. | Druck | Was du prüfst |
|---|---|---|---|
| `Probe_Display.step` | 24 g, 15 mm hoch, **Stand 13.12.** (USB-Loch 0,8 mm weiter vorn und 1 mm tiefer) | Anschlagkante aufs Bett, Front nach oben, keine Stützen | Display lässt sich einpressen, sitzt fest und **bündig**; kein Wackeln; USB-Stecker passt durchs Seitenloch; Anschlagkante trifft den Geräterand, nicht die Bauteile |
| `Probe_LS_Sitz.step` | 14 g, 12 mm hoch | Rückseite aufs Bett, keine Stützen | Lautsprecherrand passt in die Randtasche; Korb geht durch den Durchgang |
| `Probe_LS_Cover.step` | 7 g, 11 mm hoch | Sichtseite aufs Bett, keine Stützen | mit Dichtring und Lautsprecher: Cover rastet an allen 3 Nasen ein, Lautsprecher sitzt fest und klappert nicht, lässt sich wieder lösen |
| `Probe_Sensor.step` | 6 g, 36 mm hoch | wie der Ständer (Rückseite unten), Brim empfohlen, keine Stützen | zusammen mit `Sensorriegel_TPU`: Platine gleitet hinein, Riegel rastet davor ein und hält ohne Display, Adern laufen zwischen den Zähnen, Schlitze sind frei |
| `Testmodell_Sensor_LS_PETG.step` | ca. 24 g, 85 × 60 × 36 mm | PETG, liegt richtig, keine Stützen, kein Brim nötig | Sensortasche und Lautsprechersitz in einem Teil auf einer 2-mm-Fußplatte (ersetzt `Probe_Sensor` und `Probe_LS_Sitz`) |

So nachstellen (Maße oben in `build123d/guition480.py`, danach `build123d/pruefen_exportieren.py --export`):

| Befund | Parameter |
|---|---|
| Display geht zu schwer hinein / Rahmen reißt | `RIPPE_UEB` kleiner (z. B. 0,15) |
| Display wackelt oder fällt heraus | `RIPPE_UEB` größer (z. B. 0,35) |
| Display geht gar nicht hinein (auch ohne Rippen zu eng) | `PASS` größer (z. B. 0,2) |
| Display steht vorn über / sitzt zu tief | `GT` an die gemessene Dicke anpassen |
| Bauteile hinten stoßen an | `FREIRAUM` größer |
| USB-Stecker trifft nicht | `USB_V`, `USB_W` |
| Lautsprecher passt nicht in die Tasche / klemmt | `LS_D` bzw. `LS_LUFT` |
| Korb stößt am Durchgang an | `BOHR_D` (und `LS_KORB_D`) |
| Lötanschlüsse stoßen an | `ANSCHL_L`, `ANSCHL_T` |
| Lautsprecher klappert unter dem Cover | `DRUCK_H` größer (+0,2) |
| Cover rastet nicht ein / zu stramm | `NASE_WULST` kleiner |
| Cover hält zu schwach | `NASE_WULST` größer |
| Sensorriegel geht zu schwer hinein / hält zu schwach | `RG_PRESS`, `RG_NT` kleiner / größer |
| Sensorplatine klappert hinter dem Riegel | `RG_DRUCK` größer |

Der Lautsprecher-Prüfkörper liegt beim Drucken flach; im echten Ständer stehen
Schlitze und Nasen 43° schräg. Die Maße stimmen trotzdem, die Rastung kann sich im
Ständer etwas anders anfühlen.

## Zusammenbau

1. Lautsprecherkabel vom Display durch den Schlitz hinter der Tasche in die Kammer
   führen und hinten durch die Lautsprecheröffnung herausziehen.
2. Kabel am Lautsprecher anlöten oder anstecken.
3. Lautsprecher in die TPU-Dichtung drücken, Kabel durch die Kerbe, Anschlüsse nach unten, zusammen in die Randtasche setzen.
4. Cover aufsetzen und an allen sieben Nasen eindrücken, bis es plan aufliegt.
   Abnehmen: Fingernagel oder Schraubendreher in die Griffkerbe unten.
5. Kabelstopfen seitlich auf das Kabel stecken und in die Durchführung drücken, bis die Lippe hinten einrastet.
   Sensorplatine links von vorn einschieben (Anschlüsse nach vorn, Chip nach außen), Adern vor der Kante nach innen führen. Dann den Sensorriegel mit den Zähnen zur Platine davor drücken, bis er einrastet, je eine Ader in den Lücken neben den Zähnen. Zum Lösen mit einer Pinzette am inneren Ende herausziehen.
6. Display gerade von vorn einpressen, bis es bündig sitzt, USB-Seite nach rechts.
   Dann das USB-Kabel durch das Seitenloch einstecken.
7. Vier TPU-Füße (`Fuss_TPU`, Ø 10 mm, stehen 3 mm vor) in die Mulden unten kleben, Fase nach unten,
   mit doppelseitigem Klebeband oder TPU-tauglichem Kleber. Gekaufte Klebefüße gehen auch. Sie
   halten den Spalt für den Reflexkanal frei.

## Vor dem Druck nachmessen

| Maß | im Modell | Parameter |
|---|---|---|
| USB-C-Mitte über Geräteunterkante | 35 mm (19.12. gemessen) | `USB_V` |
| USB-C-Mitte hinter der Glasfront | 7,8 mm (19.12. gemessen) | `USB_W` |
| Lage Lautsprecherstecker auf der Rückseite | 29 mm rechts der Mitte, 49 mm über Unterkante | `DFG_U`, `DFG_V` |
| Bauteilhöhe hinter dem Gehäuserand | max. 5 mm | `FREIRAUM` |
| Lautsprecher: Randdurchmesser / Randdicke | 40 / 2 mm | `LS_D`, `LS_RAND_T` |
| Lautsprecher: Korb direkt hinter dem Rand | < 36,6 mm | `LS_KORB_D`, `BOHR_D` |
| Presssitz | 0,2 mm Luft + 0,25 mm Rippe | `PASS`, `RIPPE_UEB` |

Diese Maße prüfst du am einfachsten mit den Prüfkörpern (siehe oben).

## Bassreflex

Die Abstimmung auf 220 Hz ist eine Annahme, weil die Thiele-Small-Daten des
Lautsprechers fehlen. Für eine andere Frequenz `FB_ZIEL` ändern und
`build123d/pruefen_exportieren.py --export` ausführen. Klingt es dröhnig, den Kanal mit etwas Watte
teilweise verschließen; klingt es dünn, eine tiefere Frequenz wählen.

## Weitere Dateien

| Datei | Zweck |
|---|---|
| `Entwurf1_verworfen/` | erster Entwurf (Keilform) |

## Annahmen der Kipprechnung

Display-Vorderteil 110 g, Lautsprecher 30 g, PETG mit 75 % (Ständer) bzw. 90 %
(Cover) effektiver Füllung, Druck senkrecht auf den oberen Rand der Bildfläche.
