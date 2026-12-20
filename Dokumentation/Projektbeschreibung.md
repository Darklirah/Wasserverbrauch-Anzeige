# Wasserverbrauch-Anzeige

[English version](Projektbeschreibung_EN.md)

Tischgerät für das Bad: zeigt den Wasserverbrauch live, warnt bei zu viel und ist nebenbei Uhr, Wetterstation und Musikspieler.

## Zeichenerklärung

| Zeichen | Bedeutung |
|---|---|
| ![Warnzeichen: gefährliche elektrische Spannung](bilder/warnung_spannung.svg) | **Achtung:** gefährliche elektrische Spannung, Lebensgefahr durch Stromschlag. Warnzeichen W012 „Warnung vor elektrischer Spannung“ nach DIN EN ISO 7010 |
| ![Allgemeines Warnzeichen](bilder/warnung_allgemein.svg) | **Vorsicht:** Gerät oder Bauteile können beschädigt werden. W001 „Allgemeines Warnzeichen“ nach DIN EN ISO 7010 |
| ![Stopp-Zeichen](bilder/zeichen_stopp.svg) | **Beachten:** wichtiger Hinweis, unbedingt lesen und einhalten |

## 1. Wozu dient das Gerät?

Die Wasserverbrauch-Anzeige steht im Bad und zeigt **während des Duschens oder Zapfens live, wie viel Wasser schon gelaufen ist**. Wird eine einstellbare Menge überschritten oder läuft das Wasser zu lange, meldet sich das Gerät mit einem Klingelton, der allmählich lauter wird.

Es hilft damit bei drei Dingen:

- **Wasser sparen:** Die Literzahl ist beim Duschen sichtbar, nicht erst auf der Jahresabrechnung.
- **Vergessene Hähne bemerken:** Läuft Wasser länger als die eingestellte Zeit, klingelt es auch bei kleiner Menge.
- **Nebenbei nützlich sein:** Fließt kein Wasser, ist das Gerät Uhr, Wetteranzeige, Raumthermometer und Musikspieler.

![Das fertige Gerät mit der Ruheseite](bilder/foto_vorn.jpg)
*Das fertige Gerät mit der Ruheseite*

![Rückseite mit Lautsprechergitter und USB-C-Anschluss](bilder/foto_hinten.jpg)
*Rückseite mit Lautsprechergitter und USB-C-Anschluss*

Die Verbrauchswerte kommen aus Home Assistant. Grundlage ist der Durchfluss, den die Wasserenthärtungsanlage (Grünbeck softliQ) meldet. Die Anzeige, der Alarm und die Bedienung laufen auf dem Gerät selbst.

> ![Stopp-Zeichen](bilder/zeichen_stopp.svg)
>
> **Was es nicht ist**  
> Das Gerät zeigt an und warnt, es sperrt kein Wasser ab. Ohne Verbindung zu Home Assistant bekommt es keine neuen Verbrauchswerte. Als Schutz gegen Wasserschäden ist es nicht gedacht.

> **Was es ist**  
> Eine Verbrauchsanzeige als Hilfe zur Reduzierung des Wasserverbrauchs, dazu Bad-Uhr und Bad-Musikplayer.


## 2. Was kann es?


### Vier Seiten, die sich selbst umschalten

Welche Seite zu sehen ist, entscheidet das Gerät: **Wasser geht vor Musik, Musik geht vor Ruheseite.**

![Wasserseite: 19 Liter gezapft, 13,8 L/min Durchfluss](bilder/anzeige_wasser.jpg)
*Wasserseite: 19 Liter gezapft, 13,8 L/min Durchfluss*

![Alarm: Die Zahl blinkt gelb und rot. Die Alarmgrenze ist hier niedriger als die Vorgabe eingestellt](bilder/anzeige_alarm.jpg)
*Alarm: Die Zahl blinkt gelb und rot. Die Alarmgrenze ist hier niedriger als die Vorgabe eingestellt*

![Musikseite mit Albumcover; lange Titel laufen durch](bilder/anzeige_musik.jpg)
*Musikseite mit Albumcover; lange Titel laufen durch*

![Musikseite mit Radiosender](bilder/anzeige_radio.jpg)
*Musikseite mit Radiosender*

![Musikauswahl, Reiter Radio](bilder/anzeige_auswahl_radio.jpg)
*Musikauswahl, Reiter Radio*

![Musikauswahl, Reiter Listen](bilder/anzeige_auswahl_listen.jpg)
*Musikauswahl, Reiter Listen*

| Seite | Wann | Inhalt |
|---|---|---|
| Wasser | Wasser läuft, Alarm oder Testlauf; danach noch 30 s Nachlauf | Gezapfte Liter als große Zahl und äußerer Ring, Durchfluss in L/min als innerer Ring |
| Musik | Music Assistant spielt oder pausiert | Cover, Titel, Interpret, Lautstärke, Stumm, vorheriger, Play/Pause, Stopp, nächster |
| Musikauswahl | Tippen auf die Ruheseite | Radiosender, Wiedergabelisten, Zufallswiedergabe; schließt nach 30 s ohne Berührung |
| Ruhe | sonst | Uhrzeit, Datum, Wetter mit 3-Tage-Vorhersage, Innentemperatur und Luftfeuchte |

Das WLAN-Symbol oben rechts zeigt die Verbindung zu Home Assistant: grün verbunden, rot getrennt.


### Wasseranzeige

- Der äußere Ring ist in drei gleich große Abschnitte geteilt: **0–12 L, 12–30 L und 30–200 L**. Kleine Mengen sind so gut ablesbar.
- Die Farbe geht fließend von **Grün über Gelb nach Rot**: bis 9 L grün, um 20 L gelb, ab 35 L rot.
- Der innere blaue Ring zeigt den Durchfluss von 0 bis 20 L/min.


### Alarm

- **Mengen-Alarm:** Ab „Ton ab“ (50 L) klingelt es leise und steigert sich bis „Volle Lautstärke ab“ (60 L).
- **Dauerfluss-Alarm:** Läuft eine Zapfung länger als 10 Minuten, klingelt es ebenfalls. Die Lautstärke steigt dann über eine Minute an.
- Die Literzahl blinkt gelb und rot, je lauter, desto schneller.
- **Quittieren:** Irgendwo auf den Bildschirm tippen. Es bleibt dann still bis zur nächsten Zapfung. Ohne Tippen endet der Mengen-Alarm mit der Zapfung.
- Jede Quittung geht mit Menge, Grund und Zeitpunkt als Ereignis `esphome.wasser_quittung` an Home Assistant. Bis zu 20 werden gespeichert, auch über einen Neustart, und nachgereicht, sobald die Verbindung steht.


### Klingelton

- Auswahl in Home Assistant: die eingebaute Standard-Klingel oder eine eigene **MP3- oder WAV-Datei**.
- Eigene Töne liegen in `/config/www/wecker` und lassen sich in Home Assistant über **Medien → My media → wecker → Verwalten** hochladen.
- Höchstens **500 KB**, längere Dateien werden gekürzt.
- Ein unvollständiger Download wird verworfen und bis zu fünfmal wiederholt.

> **Klingeltöne mit 48 kHz speichern**  
> Die Tonausgabe läuft mit 48 kHz. Andere Abtastraten rechnet das Gerät um. Dateien mit 48 kHz vermeiden die Umrechnung und mögliche Probleme.


### Musik

- Das Gerät ist ein Lautsprecher für **Music Assistant**. Musik lässt sich am Gerät oder in Home Assistant starten.
- Beginnt eine Zapfung, **pausiert die Musik**. Nach dem Zapfungsende läuft sie weiter.
- „Zurück“ in der Musikauswahl zeigt die Ruheseite, während die Musik weiterspielt. Tippen auf die Ruheseite führt wieder zur Musikseite.
- Bis ein Titel spielt, dreht sich eine Ladeanzeige.


### Raumklima und Helligkeit

- Ein SHT31-Sensor in der linken Seitenwand misst **Temperatur und Luftfeuchte**. Die Werte stehen auf der Ruheseite und in Home Assistant.
- Die Ruheseite wird nach 60 s ohne Berührung dunkler. Berühren, Wasser oder Musik macht sie wieder hell.


### Einstellungen in Home Assistant

Alle Werte lassen sich auf der Geräteseite ändern und bleiben nach einem Neustart erhalten. Die Tabelle nennt die Vorgaben.

| Einstellung | Vorgabe | Bereich | Wirkung |
|---|---|---|---|
| Ton ab | 50 L | 1–200 L | Menge, ab der es klingelt |
| Volle Lautstärke ab | 60 L | 1–200 L | Ende des Lautstärkeanstiegs |
| Dauerfluss-Alarm nach | 10 min | 1–120 min | Höchstdauer einer Zapfung |
| Lautstärke Beginn / maximal | 10 % / 80 % | 0–100 % | Anfang und Ende des Anstiegs |
| Lautstärke-Obergrenze | 30 % | 5–100 % | Grenze für Klingel und Piepton |
| Wasseranzeige Nachlauf | 30 s | 0–600 s | So lange bleibt die Wasserseite nach dem Zapfen stehen |
| Helligkeit / gedimmt | 100 % / 10 % | 5–100 % / 1–100 % | Bildschirmhelligkeit |
| Dimmen nach | 60 s | 0–3600 s | 0 = nie dimmen |
| Abfrageintervall Innensensor | 30 s | 2–300 s | 5–10 s sind ein guter Wert, wenn es schneller reagieren soll |

Zum Prüfen gibt es drei Schalter: **Testlauf** simuliert eine Zapfung bis 80 L mit Ring, Farben und Alarm. **Piepton-Test** gibt 20 s lang einen leisen Ton aus. **Testmodus** blendet echte Zapfungen aus und muss nach dem Testen wieder ausgeschaltet werden.


## 3. Aufbau und Maße

![Maßzeichnung, alle Angaben in mm](bilder/masszeichnung.svg)
*Maßzeichnung, alle Angaben in mm*

![Schnitt durch die Mitte, links vorn](bilder/schnitt_gesamt.png)
*Schnitt durch die Mitte, links vorn*

1. Display, bündig in die Front eingepresst
2. Freiraum hinter dem Display für Stecker und Leitungen
3. Geschlossene Lautsprecherkammer mit Bassreflexkanal durch den Boden
4. Lautsprecher 40 mm
5. TPU-Dichtung
6. Cover, hält den Lautsprecher fest
7. Lautsprechergitter
8. TPU-Fuß

![Linke Seite: vier Schlitze vor dem Sensor](bilder/cad_links.png)
*Linke Seite: vier Schlitze vor dem Sensor*

![Dieselbe Seite am fertigen Gerät](bilder/foto_links.jpg)
*Dieselbe Seite am fertigen Gerät*


### Elektronik

| Bauteil | Angabe |
|---|---|
| Display | Guition ESP32-S3-4848S040, 4 Zoll, 480 × 480, Touch, Versorgung über USB-C |
| Netzteil | USB-C, 5 V, **mindestens 2 A, besser 3 A**, z. B. das [Raspberry Pi 15W USB-C Power Supply (5,1 V, 3 A)](https://www.raspberrypi.com/products/type-c-power-supply/) |
| Lautsprecher | Ø 40 mm, 20 mm tief, 8 Ω, 3 W: [verbautes Modell bei Amazon (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8) |
| Sensor | SHT31-Platine, 10,5 × 13 mm, I²C-Adresse 0x44 |
| Leitungen | 4 dünne Adern mit 4-poligem Stecker für den Sensor, 2-adriges Lautsprecherkabel ca. 1 × 2 mm mit 2-poligem Stecker, beide Stecker mit Rastermaß 1 mm |

Das Display muss vor dem Einbau umgebaut werden, siehe das nächste Kapitel.


## 4. Umbau des Displays

Das Display wird als Schaltermodul mit Relais-Anschlüssen geliefert. Für Ton, Sensor und flaches Gehäuse sind vier Änderungen nötig: Der Tonausgang wird umgelötet, der große Stecker entfernt, der serielle Anschluss als zweiter I²C-Bus genutzt und dort die Versorgung von 5 V auf 3,3 V umgebaut.

> [!CAUTION]
> ![Warnzeichen: gefährliche elektrische Spannung](bilder/warnung_spannung.svg) ![Stopp-Zeichen](bilder/zeichen_stopp.svg)
>
> **Zuerst spannungsfrei machen**  
> USB abziehen. Wandversionen mit Relais haben einen Netzspannungssockel (230 V): Das Display vor allen Arbeiten davon trennen und **nie wieder darauf stecken**. Es wird danach nur noch über USB-C versorgt.

![Rückseite des Display-Boards, vereinfachte Skizze. Rot: wird entfernt, grün: wird benutzt](bilder/umbau_platine.svg)
*Rückseite des Display-Boards, vereinfachte Skizze. Rot: wird entfernt, grün: wird benutzt*

1. Lautsprecheranschluss P7, Aufdruck „speak“
2. Lötbrücken für den Tonausgang, rechts vergrößert
3. Großer Stecker H1: wird entfernt
4. Serieller Anschluss P1: hier kommt der Sensor dran
5. Q1 (SOT23), Kurzschlussschutz der 5 V an P1: wird entfernt
6. S3, hier liegen 3,3 V an: Startpunkt der Drahtbrücke (grüne Linie)


### Tonausgang freischalten

Ab Werk führen die Leitungen GPIO1, GPIO2 und GPIO40 zu den Relais. Der Verstärker NS4168 sitzt schon auf dem Board, ist aber nicht verbunden.

- Die drei 0-Ω-Brücken **R25, R26 und R27 auslöten** und auf den Nachbarplätzen **R21, R22 und R23 einlöten**.
- Mit dem Multimeter prüfen: R21–R23 haben Durchgang, R25–R27 sind offen, kein Kurzschluss zwischen den Nachbarplätzen.
- Den Lautsprecher an P7 anstecken: 2-poliger Stecker, **Rastermaß 1 mm**. **Keine der beiden Adern mit GND verbinden**, der Verstärker hat einen Brückenausgang.
- Die Relais lassen sich danach nicht mehr verwenden.

![Umgebauter Tonausgang: R21–R23 sind bestückt, R25–R27 leer. Links der Lautsprecheranschluss P7, daneben der Verstärker NS4168](bilder/foto_umbau_ton.jpg)
*Umgebauter Tonausgang: R21–R23 sind bestückt, R25–R27 leer. Links der Lautsprecheranschluss P7, daneben der Verstärker NS4168*


### Großen Stecker entfernen

Die 8-polige Buchsenleiste **H1** (2 × 4 Kontakte) steht nach hinten ab und passt nicht in den nur 5 mm tiefen Freiraum hinter dem Display. Deshalb wird sie ausgelötet. Danach die Lötflächen auf Kurzschlüsse prüfen, denn 5 V und GND liegen dort dicht bei den GPIOs.

Verloren geht dadurch nichts: GPIO1, GPIO2 und GPIO40 braucht jetzt der Verstärker. RX, TX und GND gibt es auch am kleinen Stecker P1.

![Der große Stecker H1 vor dem Entfernen](bilder/foto_umbau_h1.jpg)
*Der große Stecker H1 vor dem Entfernen*


### Serielle Schnittstelle als zweiter I²C-Bus

Der erste I²C-Bus gehört dem Touchscreen. Für den SHT31 wird der serielle Anschluss P1 umgenutzt: **TX wird zu SDA, RX wird zu SCL**. Die Umstellung der Signale ist reine Einstellung in der Firmware. Nur die Versorgung muss umgebaut werden, siehe unten.

- Der Sensorstecker ist 4-polig mit **Rastermaß 1 mm**.
- Das serielle Log ist abgeschaltet, weil es dieselben Pins benutzt. Das Log kommt stattdessen über WLAN.
- Zum Flashen über USB den Sensor am besten abziehen, denn auch USB läuft über RX und TX. Updates über WLAN stört er nicht.

![Stecker P1 nach dem Umbau, Blick auf die Rückseite des Display-Boards. GND liegt zur RST-Taste hin. Am Pin mit dem Aufdruck „+5V“ liegen jetzt 3,3 V](bilder/stecker_p1.svg)
*Stecker P1 nach dem Umbau, Blick auf die Rückseite des Display-Boards. GND liegt zur RST-Taste hin. Am Pin mit dem Aufdruck „+5V“ liegen jetzt 3,3 V*


### Versorgung an P1 von 5 V auf 3,3 V umbauen

Ab Werk liefert P1 **5 V** über Q1, ein kleines Bauteil im SOT23-Gehäuse, das den Ausgang gegen Kurzschluss schützt. Der Sensor soll mit 3,3 V laufen, deshalb **muss Q1 entfernt werden**, und der Pin wird neu versorgt.

1. **Q1 komplett auslöten.** Bleibt er drin, treffen 5 V und 3,3 V aufeinander, und das Board kann zerstört werden.
2. Mit dem Multimeter prüfen: Der Pin „+5V“ von P1 hat keine Verbindung mehr zur 5-V-Versorgung, und die drei Lötpads von Q1 sind untereinander nicht verbunden.
3. Eine isolierte **Drahtbrücke vom Lötpunkt S3 (3,3 V) zum einzelnen Lötpad von Q1** einlöten. Von diesem Pad führt die Leiterbahn zum Pin „+5V“ von P1. Die beiden anderen Pads von Q1 bleiben frei. Vorher an S3 nachmessen, dass dort 3,3 V anliegen.
4. Vor dem Anstecken des Sensors messen: zwischen dem Pin „+5V“ und GND müssen **3,3 V** anliegen.

![Rot eingekreist: Q1, muss entfernt werden. Grün: die einzulötende Drahtbrücke von S3 zum Lötpad von Q1. Das rote Kabel stammt von früheren Versuchen und gehört nicht dazu](bilder/foto_umbau_bruecke.jpg)
*Rot eingekreist: Q1, muss entfernt werden. Grün: die einzulötende Drahtbrücke von S3 zum Lötpad von Q1. Das rote Kabel stammt von früheren Versuchen und gehört nicht dazu*

![Q1 beim Auslöten: Ein Anschluss ist schon gelöst. Das Bauteil muss ganz entfernt werden](bilder/foto_umbau_q1.jpg)
*Q1 beim Auslöten: Ein Anschluss ist schon gelöst. Das Bauteil muss ganz entfernt werden*

![Stecker P1 mit Aufdruck, links daneben Q1 vor dem Entfernen. Die Drahtbrücke fehlt hier noch](bilder/foto_umbau_p1.jpg)
*Stecker P1 mit Aufdruck, links daneben Q1 vor dem Entfernen. Die Drahtbrücke fehlt hier noch*

> [!CAUTION]
> ![Allgemeines Warnzeichen](bilder/warnung_allgemein.svg)
>
> **Vorsicht: Die 3,3 V sind nach außen nicht abgesichert**  
> Mit Q1 ist auch der Kurzschlussschutz entfernt. Ein Kurzschluss am Stecker oder am Sensorkabel trifft direkt die 3,3-V-Versorgung des Boards und kann das Display zerstören. Den Sensor **nur stromlos** an- und abstecken, vorher Belegung und Kurzschlussfreiheit prüfen und nichts anderes an P1 anschließen. Der Aufdruck „+5V“ auf der Platine stimmt nicht mehr.


### Verwendete GPIOs

| Funktion | Signal | GPIO |
|---|---|---|
| Ton (I²S zum NS4168) | BCLK | GPIO1 |
|  | LRCLK | GPIO2 |
|  | DATA | GPIO40 |
| Sensor, zweiter I²C-Bus (P1), 50 kHz | SDA | GPIO43 (TX) |
|  | SCL | GPIO44 (RX) |
| Touchscreen, erster I²C-Bus (unverändert) | SDA | GPIO19 |
|  | SCL | GPIO45 |


## 5. Hinweise zum 3D-Druck

Alle Teile liegen als STEP-Datei **bereits in Drucklage** im Ordner `CAD/Guition480_Gehaeuse/Druckteile`. Für den ganzen Satz reichen zwei Dateien:

| Datei | Inhalt | Material |
|---|---|---|
| `Druck_PETG_Gehaeuse_und_Cover.step` | Ständer und Cover, 194 × 108 mm, 79 mm hoch | PETG |
| `Druck_TPU_Teile.step` | Dichtung, Kabelstopfen, Sensorriegel, vier Füße | TPU 85A–95A |


### Ständer: Stützen nur an zwei Stellen

Der Ständer liegt mit der **Rückseite auf dem Druckbett**, die Display-Seite zeigt schräg nach oben. So sind fast alle Wände steil genug. Gestützt werden nur der Absatz im Lautsprecherring und die Griffkerbe.

![Drucklage: Rückseite auf dem Bett](bilder/drucklage_st.png)
*Drucklage: Rückseite auf dem Bett*

![Blick von unten auf die Bettseite, Stützen grün](bilder/stuetzen_unten.png)
*Blick von unten auf die Bettseite, Stützen grün*

1. **Lautsprecherring: Stütze nötig**
2. **Griffkerbe am unteren Rand: Stütze nötig** (14 × 8 mm, 1,5 mm hoch)
3. Alle sieben Löcher für die Rastnasen: **keine** Stützen


### Die Stütze am Lautsprecherring

In der Lautsprechertasche springt die Wand 4,2 mm über dem Druckbett nach innen. Auf diesem Absatz liegt später die TPU-Dichtung, er muss deshalb **eben und glatt** werden. Ohne Stütze hängt die erste Lage durch, die Dichtung liegt nicht sauber an, und das Cover kann abstehen.

![Schnitt durch den Lautsprecherring in Drucklage, unten das Druckbett](bilder/stuetzen_detail.png)
*Schnitt durch den Lautsprecherring in Drucklage, unten das Druckbett*

1. Stützring (grün): innen Ø 36,6 mm, außen Ø ca. 40 mm, 4,2 mm hoch, direkt vom Druckbett
2. Der gestützte Absatz. Außen läuft er über eine 45°-Schräge aus, die sich selbst trägt
3. Ausbuchtung für die Lötanschlüsse: hier gibt es keinen Absatz, der Stützring bleibt offen
4. Loch für eine Rastnase: ohne Stütze drucken

- **Stützen im Slicer von Hand setzen**, zum Beispiel mit dem Werkzeug zum Aufmalen. Automatische Stützen füllen sonst auch die Rastnasen-Löcher und Teile der Kammer.
- Einstellung **nur auf dem Druckbett** wählen.
- Nur die ringförmige Unterseite des Absatzes und die Decke der Griffkerbe markieren.
- Nach dem Druck den Stützring von der Rückseite aus herauslösen und alle Reste vom Absatz entfernen.
- **Vor dem Zusammenbau prüfen:** Dichtung einlegen. Sie muss ringsum flach aufliegen und darf nicht kippeln.


### Druckeinstellungen

| Teil | Lage | Empfehlung |
|---|---|---|
| Ständer | Rückseite auf dem Bett | 0,2 mm Schicht, mindestens 4 Wände für eine dichte Kammer, 25 % Gyroid, Stützen wie oben |
| Cover | Sichtseite auf dem Bett, Rastnasen nach oben | 0,2 mm Schicht, 4 Wände, 40 % Gyroid, keine Stützen |
| Lautsprecher-Dichtung | flacher Ring auf dem Bett, Kragen nach oben | TPU, keine Stützen |
| Kabelstopfen | Flansch auf dem Bett | TPU, 2 Wände und 10–15 % Füllung, damit er weich bleibt; den 0,3-mm-Schlitz bei Bedarf nachschneiden |
| Sensorriegel | Querstück auf dem Bett, Zähne nach oben | TPU, langsam drucken, am besten zwei bis drei Stück |
| Füße (4 Stück) | Klebefläche auf dem Bett, Fase oben | TPU, keine Stützen |

Gegen eine breit gedrückte erste Schicht hilft ein Ausgleich (Elephant Foot) von 0,2 mm. Er hält auch die Rastnasen-Löcher frei.

![Cover mit sieben Rastnasen](bilder/teil_Cover.png)
*Cover mit sieben Rastnasen*

![Dichtung, oben die Kerbe für das Kabel](bilder/teil_Dichtung.png)
*Dichtung, oben die Kerbe für das Kabel*

![Kabelstopfen mit Schlitz](bilder/teil_Kabelstopfen.png)
*Kabelstopfen mit Schlitz*

![Sensorriegel mit drei Zähnen](bilder/teil_Sensorriegel.png)
*Sensorriegel mit drei Zähnen*


### Rastnasen am Cover können abbrechen

Das Cover wird mit den Rastnasen nach oben gedruckt. Die Druckschichten liegen dadurch **quer zu den Nasen**, und genau dort sind sie schwach. Bei Nachdrucken sind Nasen abgebrochen. Es gibt zwei Auswege:

- **Cover festkleben:** ein paar Punkte Sekundenkleber am Rand genügen. So ist es beim gezeigten Gerät gelöst. Hinter das Cover muss man nur wieder, wenn der Lautsprecher defekt ist.
- **Modell ändern:** die Nasen im CAD-Modell stärker machen und das Cover neu drucken.

> **Vor dem Kleben**  
> Erst den Ton testen, danach kleben. Den Kleber sparsam auftragen, damit nichts an die Membran des Lautsprechers läuft.


## 6. Sensor vorbereiten: Leitungen von der Rückseite anlöten

> [!CAUTION]
> **Vor dem Einbau beachten**  
> Die vier Leitungen müssen von der **Rückseite** der Platine kommen, also von der Seite mit den Kondensatoren und Widerständen. Der Messchip sitzt auf der **Vorderseite**. Nur so passt der Sensorriegel.

Im Gehäuse zeigt der Messchip nach außen zu den Schlitzen. Die Rückseite der Platine zeigt in den Innenraum. Kommen die Leitungen von dort, laufen sie direkt ins Gehäuse. Kommen sie von der Vorderseite, müssen sie um die Platinenkante herum, genau dort, wo der Riegel sitzt.

![So ist es richtig: Leitungen auf der Rückseite, der rote Riegel sitzt frei vor der Kante](bilder/platine_richtig.png)
*So ist es richtig: Leitungen auf der Rückseite, der rote Riegel sitzt frei vor der Kante*

![Dieselbe Platine von der Vorderseite: Hier sind nur die Lötpunkte zu sehen](bilder/platine_richtig2.png)
*Dieselbe Platine von der Vorderseite: Hier sind nur die Lötpunkte zu sehen*

- Adern von der Rückseite durch die Löcher stecken und verlöten.
- Überstehende Drahtenden auf der **Vorderseite** kurz abschneiden. Dort sind nur etwa 1,3 mm Platz.
- Beim Löten darf kein Flussmittel und kein Reiniger an die Messöffnung des Sensors kommen.


### Anschlussbelegung

| Platine | Aderfarbe im Foto | Display-Board, Stecker P1 |
|---|---|---|
| `SDA` | grün | TX (GPIO43) |
| `SCL` | gelb | RX (GPIO44) |
| `GND` | schwarz | GND |
| `VIN` | rot | Aufdruck „+5V“, nach dem Umbau 3,3 V |

Auf der Platine ist SDA als „SAA/RH“ aufgedruckt. Entscheidend ist die Belegung, nicht die Aderfarbe: Vor dem ersten Einschalten am eigenen Stecker nachprüfen.

![Rückseite mit Kondensatoren und Widerständen: Von hier sollen die Leitungen kommen](bilder/foto_platine_rueck.jpg)
*Rückseite mit Kondensatoren und Widerständen: Von hier sollen die Leitungen kommen*

![Vorderseite mit Beschriftung und Messchip](bilder/foto_platine_chip.jpg)
*Vorderseite mit Beschriftung und Messchip*

![Von der Seite: rechts die Vorderseite mit dem Chip, links die Rückseite](bilder/foto_platine_seite.jpg)
*Von der Seite: rechts die Vorderseite mit dem Chip, links die Rückseite*

> **Die Fotos zeigen den Einbau ohne Riegel**  
> Beim fotografierten Gerät sind alle Leitungen auf der **Vorderseite** angelötet, weil der Sensorriegel dort nicht verwendet wird. Das Display und die Leitungen halten den Sensor in Position. Wer den Riegel nutzen will, lötet die Leitungen von der Rückseite an, wie in den CAD-Bildern oben.


## 7. Zusammenbau

![Alle Teile in Einbaurichtung](bilder/explosion.png)
*Alle Teile in Einbaurichtung*

1. Cover
2. Lautsprecher
3. TPU-Dichtung für den Lautsprecher
4. Ständer
5. SHT31-Sensorplatine
6. Sensorriegel
7. Kabelstopfen
8. Display
9. Vier Füße

**Vorbereitet sein sollten:** Stützen entfernt, Display umgebaut (Tonausgang, Stecker H1 und Q1 entfernt, 3,3 V an P1), Firmware aufgespielt, Sensorleitungen von der Rückseite angelötet. Am besten alles vor dem Einbau einmal lose zusammenstecken und mit **Piepton-Test** und der Anzeige „Innen … °C“ prüfen.


### Schritt 1: Lautsprecherkabel durchführen

Das Kabel durch die kleine Öffnung in der Wand hinter dem Display führen und hinten durch die Lautsprecheröffnung herausziehen. Den Stecker auf der Display-Seite lassen.


### Schritt 2: Lautsprecher anlöten

Das Kabel an den Lautsprecher löten. Die Anschlüsse zeigen später nach **unten** in die Ausbuchtung.


### Schritt 3: Dichtung und Lautsprecher einsetzen

Den Lautsprecher in die TPU-Dichtung drücken. Das Kabel läuft durch die Kerbe der Dichtung. Beides zusammen in die Tasche setzen, Anschlüsse nach unten.


### Schritt 4: Cover aufrasten

Cover auflegen und an allen sieben Rastnasen andrücken, bis es **ringsum plan** aufliegt. Steht es ab, zuerst auf Stützreste am Lautsprecherring und den Sitz der Dichtung prüfen. Zum Abnehmen unten in die Griffkerbe greifen. Sind Nasen abgebrochen, das Cover an ein paar Stellen mit Sekundenkleber festkleben, siehe Hinweise zum 3D-Druck.


### Schritt 5: Kabelstopfen setzen

Den Stopfen über seinen Schlitz seitlich auf das Lautsprecherkabel stecken und von der Display-Seite in die Öffnung drücken, bis er einrastet. Er dichtet die Lautsprecherkammer ab.


### Schritt 6: Sensor einschieben und verriegeln

Die Platine links von vorn in die Nut schieben: **Chip nach außen** zu den Schlitzen, Lötpunkte nach vorn, Leitungen nach innen. Danach den Riegel mit den Zähnen zur Platine davor drücken, bis er einrastet. Die Zähne stehen zwischen den Adern.

![Schnitt von oben durch den Sensorplatz: links außen, unten das Display](bilder/sensor_schnitt.png)
*Schnitt von oben durch den Sensorplatz: links außen, unten das Display*

1. Lüftungsschlitze in der Seitenwand
2. Messchip, zeigt nach außen
3. Platine
4. Lötpunkt auf der Vorderseite, flach gehalten
5. Leitung, geht von der Rückseite direkt in den Innenraum
6. Sensorriegel
7. Display, sichert den Riegel von vorn

Zum Lösen den Riegel mit einer Pinzette am inneren Ende herausziehen. Der Riegel kann auch entfallen: Dann halten das Display und die Leitungen den Sensor in Position.


### Schritt 7: Leitungen verlegen und anstecken

![Blick von vorn ohne Display](bilder/innen.png)
*Blick von vorn ohne Display*

![Derselbe Bereich am echten Gerät, ohne Sensorriegel und noch ohne Kabelstopfen](bilder/foto_innen.jpg)
*Derselbe Bereich am echten Gerät, ohne Sensorriegel und noch ohne Kabelstopfen*

1. Sensorriegel vor der Platine
2. Sensorleitungen
3. Kabelstopfen in der Durchführung
4. USB-C-Loch

Sensor- und Lautsprecherstecker am Display anstecken. Die Leitungen flach in den 5 mm tiefen Freiraum legen, nicht auf den Rand. **Oben ist der Freiraum nur etwa 2 mm tief**, dort keine Leitungen verlegen.


### Schritt 8: Display einpressen

USB-Seite nach rechts, gerade ansetzen und gleichmäßig am Rand eindrücken, bis das Glas bündig mit der Front ist. Keine Leitung einklemmen. Zum Herausnehmen einen kleinen Saugheber verwenden.


### Schritt 9: Füße kleben

Die vier TPU-Füße in die Mulden im Boden kleben, Fase nach unten, mit doppelseitigem Klebeband oder TPU-tauglichem Kleber. Sie halten den Bassreflexkanal im Boden frei.


### Schritt 10: Anschließen und prüfen

Das USB-Kabel erst jetzt durch das Loch rechts einstecken. Das Netzteil muss **mindestens 2 A, besser 3 A** liefern (siehe Kapitel 8).

- WLAN-Symbol wird grün
- Innentemperatur und Luftfeuchte erscheinen oben links
- **Testlauf** in Home Assistant einschalten: Ring, Farben, Klingel und Quittieren funktionieren
- Ohne Ton ist der Lautsprecher still und bleibt kühl

![Fertig aufgebaut, USB-C auf der rechten Seite](bilder/foto_rechts.jpg)
*Fertig aufgebaut, USB-C auf der rechten Seite*


## 8. Liste aller Bauteile

Alles, was für ein Gerät gebraucht wird. Die Druckdateien liegen im Ordner `CAD/Guition480_Gehaeuse/Druckteile`.


### Kaufen: Elektronik

| Bild | Bauteil | Anzahl | Herkunft | Wo? |
|---|---|---|---|---|
| ![Display](bilder/klein_display.png) | **Display** Guition ESP32-S3-4848S040, 4 Zoll, 480 × 480, mit Touch | 1 | Kaufen | AliExpress, Suchbegriff `ESP32-S3-4848S040`; [Herstellerseite](https://www.guition.com/esp32-display-module/4-inch-esp32s3-display-module) |
| ![Sensorplatine SHT3x](bilder/klein_sensor.png) | **Temperatur- und Feuchtesensor** SHT31 (SHT3x), Platine 10,5 × 13 mm, I²C | 1 | Kaufen | [Amazon (B0FPQRBJ64)](https://www.amazon.de/dp/B0FPQRBJ64) |
| ![Lautsprecher](bilder/klein_lautsprecher.png) | **Lautsprecher** Ø 40 mm, 20 mm tief, 8 Ω, 3 W | 1 | Kaufen | [Amazon (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8) |
| ![Netzteil](bilder/klein_netzteil.svg) | **Netzteil** USB-C, 5 V, mindestens 2 A, besser 3 A, z. B. Raspberry Pi 15W USB-C Power Supply | 1 | Kaufen | [BerryBase](https://www.berrybase.de/offizielles-raspberry-pi-usb-c-netzteil-5-1v-3-0a-eu-schwarz); [Herstellerseite](https://www.raspberrypi.com/products/type-c-power-supply/) |
| ![Kabel mit 4-poligem Stecker](bilder/klein_kabel4.svg) | **JST-Stecker 4-polig**, Rastermaß 1 mm, mit Kabel: für den Sensor | 1 | Kaufen | Elektronikhandel, am besten **fertig vorgecrimpt** mit Kabel; Suchbegriff „JST SH 1,0 mm 4-polig mit Kabel“ |
| ![Kabel mit 2-poligem Stecker](bilder/klein_kabel2.svg) | **JST-Stecker 2-polig**, Rastermaß 1 mm, mit Kabel ca. 1 × 2 mm: für den Lautsprecher | 1 | Kaufen | Elektronikhandel, am besten **fertig vorgecrimpt** mit Kabel; Suchbegriff „JST SH 1,0 mm 2-polig mit Kabel“ |
| ![Isolierter Draht](bilder/klein_draht.svg) | **Isolierter dünner Draht** für die 3,3-V-Brücke | 1 kurzes Stück | Kaufen | Elektronikhandel oder Restekiste |


### Selbst drucken: Gehäuse

| Bild | Bauteil | Anzahl | Herkunft | Material und Datei |
|---|---|---|---|---|
| ![Ständer](bilder/klein_staender.png) | **Ständer** | 1 | Selbst drucken | PETG, `Staender.step` |
| ![Cover](bilder/klein_cover.png) | **Cover** mit Lautsprechergitter | 1 | Selbst drucken | PETG, `Cover.step` |
| ![Lautsprecher-Dichtung](bilder/klein_dichtung.png) | **Lautsprecher-Dichtung** | 1 | Selbst drucken | TPU, `Dichtung_LS_TPU.step` |
| ![Kabelstopfen](bilder/klein_kabelstopfen.png) | **Kabelstopfen** | 1 | Selbst drucken | TPU, `Kabelstopfen_TPU.step` |
| ![Sensorriegel](bilder/klein_sensorriegel.png) | **Sensorriegel**, kann entfallen | 1 | Selbst drucken | TPU, `Sensorriegel_TPU.step` |
| ![Fuß](bilder/klein_fuss.png) | **Fuß** | 4 | Selbst drucken | TPU, `Fuss_TPU.step` |


### Kaufen: Verbrauchsmaterial

| Bild | Bauteil | Anzahl | Herkunft | Wo? |
|---|---|---|---|---|
| ![Filamentspule PETG](bilder/klein_petg.svg) | **PETG-Filament** für Ständer und Cover | 1 Spule | Kaufen | 3D-Druck-Handel |
| ![Filamentspule TPU](bilder/klein_tpu.svg) | **TPU-Filament** 85A–95A für Dichtung, Kabelstopfen, Sensorriegel und Füße | kleine Menge | Kaufen | 3D-Druck-Handel |
| ![Sekundenkleber](bilder/klein_kleber.svg) | **Sekundenkleber** zum Festkleben des Covers | ein paar Tropfen | Kaufen | beliebig |
| ![Doppelseitiges Klebeband](bilder/klein_klebeband.svg) | **Doppelseitiges Klebeband** oder TPU-tauglicher Kleber für die Füße | 4 kleine Stücke | Kaufen | beliebig |
