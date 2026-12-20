SPRACHE="de"; TITEL="Wasserverbrauch-Anzeige"
UNTER="Tischgerät für das Bad: zeigt den Wasserverbrauch live, warnt bei zu viel und ist nebenbei Uhr, Wetterstation und Musikspieler."
ANDERE=("Projektbeschreibung_EN","English version")
ZEICHEN=("Zeichenerklärung","Zeichen","Bedeutung",
 ("warnung_spannung.svg","Warnzeichen: gefährliche elektrische Spannung","**Achtung:** gefährliche elektrische Spannung, Lebensgefahr durch Stromschlag. Warnzeichen W012 „Warnung vor elektrischer Spannung“ nach DIN EN ISO 7010"),
 ("warnung_allgemein.svg","Allgemeines Warnzeichen","**Vorsicht:** Gerät oder Bauteile können beschädigt werden. W001 „Allgemeines Warnzeichen“ nach DIN EN ISO 7010"),
 ("zeichen_stopp.svg","Stopp-Zeichen","**Beachten:** wichtiger Hinweis, unbedingt lesen und einhalten"))

kap("Wozu dient das Gerät?")
p("Die Wasserverbrauch-Anzeige steht im Bad und zeigt **während des Duschens oder Zapfens live, wie viel Wasser schon gelaufen ist**. Wird eine einstellbare Menge überschritten oder läuft das Wasser zu lange, meldet sich das Gerät mit einem Klingelton, der allmählich lauter wird.")
p("Es hilft damit bei drei Dingen:")
ul("**Wasser sparen:** Die Literzahl ist beim Duschen sichtbar, nicht erst auf der Jahresabrechnung.","**Vergessene Hähne bemerken:** Läuft Wasser länger als die eingestellte Zeit, klingelt es auch bei kleiner Menge.","**Nebenbei nützlich sein:** Fließt kein Wasser, ist das Gerät Uhr, Wetteranzeige, Raumthermometer und Musikspieler.")
bild(("foto_vorn.jpg","Das fertige Gerät mit der Ruheseite"),("foto_hinten.jpg","Rückseite mit Lautsprechergitter und USB-C-Anschluss"))
p("Die Verbrauchswerte kommen aus Home Assistant. Grundlage ist der Durchfluss, den die Wasserenthärtungsanlage (Grünbeck softliQ) meldet. Die Anzeige, der Alarm und die Bedienung laufen auf dem Gerät selbst.")
note("warn","Was es nicht ist","Das Gerät zeigt an und warnt, es sperrt kein Wasser ab. Ohne Verbindung zu Home Assistant bekommt es keine neuen Verbrauchswerte. Als Schutz gegen Wasserschäden ist es nicht gedacht.",("zeichen_stopp.svg","Stopp-Zeichen"))
note("ok","Was es ist","Eine Verbrauchsanzeige als Hilfe zur Reduzierung des Wasserverbrauchs, dazu Bad-Uhr und Bad-Musikplayer.")

kap("Was kann es?")
h3("Vier Seiten, die sich selbst umschalten")
p("Welche Seite zu sehen ist, entscheidet das Gerät: **Wasser geht vor Musik, Musik geht vor Ruheseite.**")
bild(("anzeige_wasser.jpg","Wasserseite: 19 Liter gezapft, 13,8 L/min Durchfluss"),("anzeige_alarm.jpg","Alarm: Die Zahl blinkt gelb und rot. Die Alarmgrenze ist hier niedriger als die Vorgabe eingestellt"),("anzeige_musik.jpg","Musikseite mit Albumcover; lange Titel laufen durch"),("anzeige_radio.jpg","Musikseite mit Radiosender"),("anzeige_auswahl_radio.jpg","Musikauswahl, Reiter Radio"),("anzeige_auswahl_listen.jpg","Musikauswahl, Reiter Listen"),kl="schirm")
tab(("Seite","Wann","Inhalt"),
 ("Wasser","Wasser läuft, Alarm oder Testlauf; danach noch 30 s Nachlauf","Gezapfte Liter als große Zahl und äußerer Ring, Durchfluss in L/min als innerer Ring"),
 ("Musik","Music Assistant spielt oder pausiert","Cover, Titel, Interpret, Lautstärke, Stumm, vorheriger, Play/Pause, Stopp, nächster"),
 ("Musikauswahl","Tippen auf die Ruheseite","Radiosender, Wiedergabelisten, Zufallswiedergabe; schließt nach 30 s ohne Berührung"),
 ("Ruhe","sonst","Uhrzeit, Datum, Wetter mit 3-Tage-Vorhersage, Innentemperatur und Luftfeuchte"))
p("Das WLAN-Symbol oben rechts zeigt die Verbindung zu Home Assistant: grün verbunden, rot getrennt.")
h3("Wasseranzeige")
ul("Der äußere Ring ist in drei gleich große Abschnitte geteilt: **0–12 L, 12–30 L und 30–200 L**. Kleine Mengen sind so gut ablesbar.","Die Farbe geht fließend von **Grün über Gelb nach Rot**: bis 9 L grün, um 20 L gelb, ab 35 L rot.","Der innere blaue Ring zeigt den Durchfluss von 0 bis 20 L/min.")
h3("Alarm")
ul("**Mengen-Alarm:** Ab „Ton ab“ (50 L) klingelt es leise und steigert sich bis „Volle Lautstärke ab“ (60 L).","**Dauerfluss-Alarm:** Läuft eine Zapfung länger als 10 Minuten, klingelt es ebenfalls. Die Lautstärke steigt dann über eine Minute an.","Die Literzahl blinkt gelb und rot, je lauter, desto schneller.","**Quittieren:** Irgendwo auf den Bildschirm tippen. Es bleibt dann still bis zur nächsten Zapfung. Ohne Tippen endet der Mengen-Alarm mit der Zapfung.","Jede Quittung geht mit Menge, Grund und Zeitpunkt als Ereignis `esphome.wasser_quittung` an Home Assistant. Bis zu 20 werden gespeichert, auch über einen Neustart, und nachgereicht, sobald die Verbindung steht.")
h3("Klingelton")
ul("Auswahl in Home Assistant: die eingebaute Standard-Klingel oder eine eigene **MP3- oder WAV-Datei**.","Eigene Töne liegen in `/config/www/wecker` und lassen sich in Home Assistant über **Medien → My media → wecker → Verwalten** hochladen.","Höchstens **500 KB**, längere Dateien werden gekürzt.","Ein unvollständiger Download wird verworfen und bis zu fünfmal wiederholt.")
note("info","Klingeltöne mit 48 kHz speichern","Die Tonausgabe läuft mit 48 kHz. Andere Abtastraten rechnet das Gerät um. Dateien mit 48 kHz vermeiden die Umrechnung und mögliche Probleme.")
h3("Musik")
ul("Das Gerät ist ein Lautsprecher für **Music Assistant**. Musik lässt sich am Gerät oder in Home Assistant starten.","Beginnt eine Zapfung, **pausiert die Musik**. Nach dem Zapfungsende läuft sie weiter.","„Zurück“ in der Musikauswahl zeigt die Ruheseite, während die Musik weiterspielt. Tippen auf die Ruheseite führt wieder zur Musikseite.","Bis ein Titel spielt, dreht sich eine Ladeanzeige.")
h3("Raumklima und Helligkeit")
ul("Ein SHT31-Sensor in der linken Seitenwand misst **Temperatur und Luftfeuchte**. Die Werte stehen auf der Ruheseite und in Home Assistant.","Die Ruheseite wird nach 60 s ohne Berührung dunkler. Berühren, Wasser oder Musik macht sie wieder hell.")
h3("Einstellungen in Home Assistant")
p("Alle Werte lassen sich auf der Geräteseite ändern und bleiben nach einem Neustart erhalten. Die Tabelle nennt die Vorgaben.")
tab(("Einstellung","Vorgabe","Bereich","Wirkung"),
 ("Ton ab","50 L","1–200 L","Menge, ab der es klingelt"),("Volle Lautstärke ab","60 L","1–200 L","Ende des Lautstärkeanstiegs"),
 ("Dauerfluss-Alarm nach","10 min","1–120 min","Höchstdauer einer Zapfung"),
 ("Lautstärke Beginn / maximal","10 % / 80 %","0–100 %","Anfang und Ende des Anstiegs"),("Lautstärke-Obergrenze","30 %","5–100 %","Grenze für Klingel und Piepton"),
 ("Wasseranzeige Nachlauf","30 s","0–600 s","So lange bleibt die Wasserseite nach dem Zapfen stehen"),
 ("Helligkeit / gedimmt","100 % / 10 %","5–100 % / 1–100 %","Bildschirmhelligkeit"),("Dimmen nach","60 s","0–3600 s","0 = nie dimmen"),
 ("Abfrageintervall Innensensor","30 s","2–300 s","5–10 s sind ein guter Wert, wenn es schneller reagieren soll"))
p("Zum Prüfen gibt es drei Schalter: **Testlauf** simuliert eine Zapfung bis 80 L mit Ring, Farben und Alarm. **Piepton-Test** gibt 20 s lang einen leisen Ton aus. **Testmodus** blendet echte Zapfungen aus und muss nach dem Testen wieder ausgeschaltet werden.")

kap("Aufbau und Maße")
bild(("masszeichnung.svg","Maßzeichnung, alle Angaben in mm"))
bild(("schnitt_gesamt.png","Schnitt durch die Mitte, links vorn"))
leg("Display, bündig in die Front eingepresst","Freiraum hinter dem Display für Stecker und Leitungen","Geschlossene Lautsprecherkammer mit Bassreflexkanal durch den Boden","Lautsprecher 40 mm","TPU-Dichtung","Cover, hält den Lautsprecher fest","Lautsprechergitter","TPU-Fuß")
bild(("cad_links.png","Linke Seite: vier Schlitze vor dem Sensor"),("foto_links.jpg","Dieselbe Seite am fertigen Gerät"))
h3("Elektronik")
tab(("Bauteil","Angabe"),
 ("Display","Guition ESP32-S3-4848S040, 4 Zoll, 480 × 480, Touch, Versorgung über USB-C"),
 ("Netzteil","USB-C, 5 V, **mindestens 2 A, besser 3 A**, z. B. das [Raspberry Pi 15W USB-C Power Supply (5,1 V, 3 A)](https://www.raspberrypi.com/products/type-c-power-supply/)"),
 ("Lautsprecher","Ø 40 mm, 20 mm tief, 8 Ω, 3 W: [verbautes Modell bei Amazon (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8)"),
 ("Sensor","SHT31-Platine, 10,5 × 13 mm, I²C-Adresse 0x44"),
 ("Leitungen","4 dünne Adern mit 4-poligem Stecker für den Sensor, 2-adriges Lautsprecherkabel ca. 1 × 2 mm mit 2-poligem Stecker, beide Stecker mit Rastermaß 1 mm"))
p("Das Display muss vor dem Einbau umgebaut werden, siehe das nächste Kapitel.")

kap("Umbau des Displays")
p("Das Display wird als Schaltermodul mit Relais-Anschlüssen geliefert. Für Ton, Sensor und flaches Gehäuse sind vier Änderungen nötig: Der Tonausgang wird umgelötet, der große Stecker entfernt, der serielle Anschluss als zweiter I²C-Bus genutzt und dort die Versorgung von 5 V auf 3,3 V umgebaut.")
note("danger","Zuerst spannungsfrei machen","USB abziehen. Wandversionen mit Relais haben einen Netzspannungssockel (230 V): Das Display vor allen Arbeiten davon trennen und !!nie wieder darauf stecken!!. Es wird danach nur noch über USB-C versorgt.",("warnung_spannung.svg","Warnzeichen: gefährliche elektrische Spannung"),("zeichen_stopp.svg","Stopp-Zeichen"))
bild(("umbau_platine.svg","Rückseite des Display-Boards, vereinfachte Skizze. Rot: wird entfernt, grün: wird benutzt"))
leg("Lautsprecheranschluss P7, Aufdruck „speak“","Lötbrücken für den Tonausgang, rechts vergrößert","Großer Stecker H1: wird entfernt","Serieller Anschluss P1: hier kommt der Sensor dran","Q1 (SOT23), Kurzschlussschutz der 5 V an P1: wird entfernt","S3, hier liegen 3,3 V an: Startpunkt der Drahtbrücke (grüne Linie)")
h3("Tonausgang freischalten")
p("Ab Werk führen die Leitungen GPIO1, GPIO2 und GPIO40 zu den Relais. Der Verstärker NS4168 sitzt schon auf dem Board, ist aber nicht verbunden.")
ul("Die drei 0-Ω-Brücken **R25, R26 und R27 auslöten** und auf den Nachbarplätzen **R21, R22 und R23 einlöten**.","Mit dem Multimeter prüfen: R21–R23 haben Durchgang, R25–R27 sind offen, kein Kurzschluss zwischen den Nachbarplätzen.","Den Lautsprecher an P7 anstecken: 2-poliger Stecker, **Rastermaß 1 mm**. **Keine der beiden Adern mit GND verbinden**, der Verstärker hat einen Brückenausgang.","Die Relais lassen sich danach nicht mehr verwenden.")
bild(("foto_umbau_ton.jpg","Umgebauter Tonausgang: R21–R23 sind bestückt, R25–R27 leer. Links der Lautsprecheranschluss P7, daneben der Verstärker NS4168"))
h3("Großen Stecker entfernen")
p("Die 8-polige Buchsenleiste **H1** (2 × 4 Kontakte) steht nach hinten ab und passt nicht in den nur 5 mm tiefen Freiraum hinter dem Display. Deshalb wird sie ausgelötet. Danach die Lötflächen auf Kurzschlüsse prüfen, denn 5 V und GND liegen dort dicht bei den GPIOs.")
p("Verloren geht dadurch nichts: GPIO1, GPIO2 und GPIO40 braucht jetzt der Verstärker. RX, TX und GND gibt es auch am kleinen Stecker P1.")
bild(("foto_umbau_h1.jpg","Der große Stecker H1 vor dem Entfernen"))
h3("Serielle Schnittstelle als zweiter I²C-Bus")
p("Der erste I²C-Bus gehört dem Touchscreen. Für den SHT31 wird der serielle Anschluss P1 umgenutzt: **TX wird zu SDA, RX wird zu SCL**. Die Umstellung der Signale ist reine Einstellung in der Firmware. Nur die Versorgung muss umgebaut werden, siehe unten.")
ul("Der Sensorstecker ist 4-polig mit **Rastermaß 1 mm**.","Das serielle Log ist abgeschaltet, weil es dieselben Pins benutzt. Das Log kommt stattdessen über WLAN.","Zum Flashen über USB den Sensor am besten abziehen, denn auch USB läuft über RX und TX. Updates über WLAN stört er nicht.")
bild(("stecker_p1.svg","Stecker P1 nach dem Umbau, Blick auf die Rückseite des Display-Boards. GND liegt zur RST-Taste hin. Am Pin mit dem Aufdruck „+5V“ liegen jetzt 3,3 V"))
h3("Versorgung an P1 von 5 V auf 3,3 V umbauen")
p("Ab Werk liefert P1 **5 V** über Q1, ein kleines Bauteil im SOT23-Gehäuse, das den Ausgang gegen Kurzschluss schützt. Der Sensor soll mit 3,3 V laufen, deshalb **muss Q1 entfernt werden**, und der Pin wird neu versorgt.")
leg("**Q1 komplett auslöten.** Bleibt er drin, treffen 5 V und 3,3 V aufeinander, und das Board kann zerstört werden.","Mit dem Multimeter prüfen: Der Pin „+5V“ von P1 hat keine Verbindung mehr zur 5-V-Versorgung, und die drei Lötpads von Q1 sind untereinander nicht verbunden.","Eine isolierte **Drahtbrücke vom Lötpunkt S3 (3,3 V) zum einzelnen Lötpad von Q1** einlöten. Von diesem Pad führt die Leiterbahn zum Pin „+5V“ von P1. Die beiden anderen Pads von Q1 bleiben frei. Vorher an S3 nachmessen, dass dort 3,3 V anliegen.","Vor dem Anstecken des Sensors messen: zwischen dem Pin „+5V“ und GND müssen **3,3 V** anliegen.")
bild(("foto_umbau_bruecke.jpg","Rot eingekreist: Q1, muss entfernt werden. Grün: die einzulötende Drahtbrücke von S3 zum Lötpad von Q1. Das rote Kabel stammt von früheren Versuchen und gehört nicht dazu"))
bild(("foto_umbau_q1.jpg","Q1 beim Auslöten: Ein Anschluss ist schon gelöst. Das Bauteil muss ganz entfernt werden"),("foto_umbau_p1.jpg","Stecker P1 mit Aufdruck, links daneben Q1 vor dem Entfernen. Die Drahtbrücke fehlt hier noch"))
note("danger","Vorsicht: Die 3,3 V sind nach außen nicht abgesichert","Mit Q1 ist auch der Kurzschlussschutz entfernt. Ein Kurzschluss am Stecker oder am Sensorkabel trifft direkt die 3,3-V-Versorgung des Boards und kann das Display zerstören. Den Sensor **nur stromlos** an- und abstecken, vorher Belegung und Kurzschlussfreiheit prüfen und nichts anderes an P1 anschließen. Der Aufdruck „+5V“ auf der Platine stimmt nicht mehr.",("warnung_allgemein.svg","Allgemeines Warnzeichen"))
h3("Verwendete GPIOs")
tab(("Funktion","Signal","GPIO"),
 ("Ton (I²S zum NS4168)","BCLK","GPIO1"),("","LRCLK","GPIO2"),("","DATA","GPIO40"),
 ("Sensor, zweiter I²C-Bus (P1), 50 kHz","SDA","GPIO43 (TX)"),("","SCL","GPIO44 (RX)"),
 ("Touchscreen, erster I²C-Bus (unverändert)","SDA","GPIO19"),("","SCL","GPIO45"))

kap("Hinweise zum 3D-Druck")
p("Alle Teile liegen als STEP-Datei **bereits in Drucklage** im Ordner `CAD/Guition480_Gehaeuse/Druckteile`. Für den ganzen Satz reichen zwei Dateien:")
tab(("Datei","Inhalt","Material"),("`Druck_PETG_Gehaeuse_und_Cover.step`","Ständer und Cover, 194 × 108 mm, 79 mm hoch","PETG"),("`Druck_TPU_Teile.step`","Dichtung, Kabelstopfen, Sensorriegel, vier Füße","TPU 85A–95A"))
h3("Ständer: Stützen nur an zwei Stellen")
p("Der Ständer liegt mit der **Rückseite auf dem Druckbett**, die Display-Seite zeigt schräg nach oben. So sind fast alle Wände steil genug. Gestützt werden nur der Absatz im Lautsprecherring und die Griffkerbe.")
bild(("drucklage_st.png","Drucklage: Rückseite auf dem Bett"),("stuetzen_unten.png","Blick von unten auf die Bettseite, Stützen grün"))
leg("**Lautsprecherring: Stütze nötig**","**Griffkerbe am unteren Rand: Stütze nötig** (14 × 8 mm, 1,5 mm hoch)","Alle sieben Löcher für die Rastnasen: **keine** Stützen")
h3("Die Stütze am Lautsprecherring")
p("In der Lautsprechertasche springt die Wand 4,2 mm über dem Druckbett nach innen. Auf diesem Absatz liegt später die TPU-Dichtung, er muss deshalb **eben und glatt** werden. Ohne Stütze hängt die erste Lage durch, die Dichtung liegt nicht sauber an, und das Cover kann abstehen.")
bild(("stuetzen_detail.png","Schnitt durch den Lautsprecherring in Drucklage, unten das Druckbett"))
leg("Stützring (grün): innen Ø 36,6 mm, außen Ø ca. 40 mm, 4,2 mm hoch, direkt vom Druckbett","Der gestützte Absatz. Außen läuft er über eine 45°-Schräge aus, die sich selbst trägt","Ausbuchtung für die Lötanschlüsse: hier gibt es keinen Absatz, der Stützring bleibt offen","Loch für eine Rastnase: ohne Stütze drucken")
ul("**Stützen im Slicer von Hand setzen**, zum Beispiel mit dem Werkzeug zum Aufmalen. Automatische Stützen füllen sonst auch die Rastnasen-Löcher und Teile der Kammer.","Einstellung **nur auf dem Druckbett** wählen.","Nur die ringförmige Unterseite des Absatzes und die Decke der Griffkerbe markieren.","Nach dem Druck den Stützring von der Rückseite aus herauslösen und alle Reste vom Absatz entfernen.","**Vor dem Zusammenbau prüfen:** Dichtung einlegen. Sie muss ringsum flach aufliegen und darf nicht kippeln.")
h3("Druckeinstellungen")
tab(("Teil","Lage","Empfehlung"),
 ("Ständer","Rückseite auf dem Bett","0,2 mm Schicht, mindestens 4 Wände für eine dichte Kammer, 25 % Gyroid, Stützen wie oben"),
 ("Cover","Sichtseite auf dem Bett, Rastnasen nach oben","0,2 mm Schicht, 4 Wände, 40 % Gyroid, keine Stützen"),
 ("Lautsprecher-Dichtung","flacher Ring auf dem Bett, Kragen nach oben","TPU, keine Stützen"),
 ("Kabelstopfen","Flansch auf dem Bett","TPU, 2 Wände und 10–15 % Füllung, damit er weich bleibt; den 0,3-mm-Schlitz bei Bedarf nachschneiden"),
 ("Sensorriegel","Querstück auf dem Bett, Zähne nach oben","TPU, langsam drucken, am besten zwei bis drei Stück"),
 ("Füße (4 Stück)","Klebefläche auf dem Bett, Fase oben","TPU, keine Stützen"))
p("Gegen eine breit gedrückte erste Schicht hilft ein Ausgleich (Elephant Foot) von 0,2 mm. Er hält auch die Rastnasen-Löcher frei.")
bild(("teil_Cover.png","Cover mit sieben Rastnasen"),("teil_Dichtung.png","Dichtung, oben die Kerbe für das Kabel"),("teil_Kabelstopfen.png","Kabelstopfen mit Schlitz"),("teil_Sensorriegel.png","Sensorriegel mit drei Zähnen"),kl="klein")
h3("Rastnasen am Cover können abbrechen")
p("Das Cover wird mit den Rastnasen nach oben gedruckt. Die Druckschichten liegen dadurch **quer zu den Nasen**, und genau dort sind sie schwach. Bei Nachdrucken sind Nasen abgebrochen. Es gibt zwei Auswege:")
ul("**Cover festkleben:** ein paar Punkte Sekundenkleber am Rand genügen. So ist es beim gezeigten Gerät gelöst. Hinter das Cover muss man nur wieder, wenn der Lautsprecher defekt ist.","**Modell ändern:** die Nasen im CAD-Modell stärker machen und das Cover neu drucken.")
note("warn","Vor dem Kleben","Erst den Ton testen, danach kleben. Den Kleber sparsam auftragen, damit nichts an die Membran des Lautsprechers läuft.")

kap("Sensor vorbereiten: Leitungen von der Rückseite anlöten")
note("danger","Vor dem Einbau beachten","Die vier Leitungen müssen von der **Rückseite** der Platine kommen, also von der Seite mit den Kondensatoren und Widerständen. Der Messchip sitzt auf der **Vorderseite**. Nur so passt der Sensorriegel.")
p("Im Gehäuse zeigt der Messchip nach außen zu den Schlitzen. Die Rückseite der Platine zeigt in den Innenraum. Kommen die Leitungen von dort, laufen sie direkt ins Gehäuse. Kommen sie von der Vorderseite, müssen sie um die Platinenkante herum, genau dort, wo der Riegel sitzt.")
bild(("platine_richtig.png","So ist es richtig: Leitungen auf der Rückseite, der rote Riegel sitzt frei vor der Kante"),("platine_richtig2.png","Dieselbe Platine von der Vorderseite: Hier sind nur die Lötpunkte zu sehen"))
ul("Adern von der Rückseite durch die Löcher stecken und verlöten.","Überstehende Drahtenden auf der **Vorderseite** kurz abschneiden. Dort sind nur etwa 1,3 mm Platz.","Beim Löten darf kein Flussmittel und kein Reiniger an die Messöffnung des Sensors kommen.")
h3("Anschlussbelegung")
tab(("Platine","Aderfarbe im Foto","Display-Board, Stecker P1"),("`SDA`","grün","TX (GPIO43)"),("`SCL`","gelb","RX (GPIO44)"),("`GND`","schwarz","GND"),("`VIN`","rot","Aufdruck „+5V“, nach dem Umbau 3,3 V"))
p("Auf der Platine ist SDA als „SAA/RH“ aufgedruckt. Entscheidend ist die Belegung, nicht die Aderfarbe: Vor dem ersten Einschalten am eigenen Stecker nachprüfen.")
bild(("foto_platine_rueck.jpg","Rückseite mit Kondensatoren und Widerständen: Von hier sollen die Leitungen kommen"),("foto_platine_chip.jpg","Vorderseite mit Beschriftung und Messchip"),("foto_platine_seite.jpg","Von der Seite: rechts die Vorderseite mit dem Chip, links die Rückseite"))
note("warn","Die Fotos zeigen den Einbau ohne Riegel","Beim fotografierten Gerät sind alle Leitungen auf der **Vorderseite** angelötet, weil der Sensorriegel dort nicht verwendet wird. Das Display und die Leitungen halten den Sensor in Position. Wer den Riegel nutzen will, lötet die Leitungen von der Rückseite an, wie in den CAD-Bildern oben.")

kap("Zusammenbau")
bild(("explosion.png","Alle Teile in Einbaurichtung"))
leg("Cover","Lautsprecher","TPU-Dichtung für den Lautsprecher","Ständer","SHT31-Sensorplatine","Sensorriegel","Kabelstopfen","Display","Vier Füße")
p("**Vorbereitet sein sollten:** Stützen entfernt, Display umgebaut (Tonausgang, Stecker H1 und Q1 entfernt, 3,3 V an P1), Firmware aufgespielt, Sensorleitungen von der Rückseite angelötet. Am besten alles vor dem Einbau einmal lose zusammenstecken und mit **Piepton-Test** und der Anzeige „Innen … °C“ prüfen.")
schritt(1,"Lautsprecherkabel durchführen",lambda:p("Das Kabel durch die kleine Öffnung in der Wand hinter dem Display führen und hinten durch die Lautsprecheröffnung herausziehen. Den Stecker auf der Display-Seite lassen."))
schritt(2,"Lautsprecher anlöten",lambda:p("Das Kabel an den Lautsprecher löten. Die Anschlüsse zeigen später nach **unten** in die Ausbuchtung."))
schritt(3,"Dichtung und Lautsprecher einsetzen",lambda:p("Den Lautsprecher in die TPU-Dichtung drücken. Das Kabel läuft durch die Kerbe der Dichtung. Beides zusammen in die Tasche setzen, Anschlüsse nach unten."))
schritt(4,"Cover aufrasten",lambda:p("Cover auflegen und an allen sieben Rastnasen andrücken, bis es **ringsum plan** aufliegt. Steht es ab, zuerst auf Stützreste am Lautsprecherring und den Sitz der Dichtung prüfen. Zum Abnehmen unten in die Griffkerbe greifen. Sind Nasen abgebrochen, das Cover an ein paar Stellen mit Sekundenkleber festkleben, siehe Hinweise zum 3D-Druck."))
schritt(5,"Kabelstopfen setzen",lambda:p("Den Stopfen über seinen Schlitz seitlich auf das Lautsprecherkabel stecken und von der Display-Seite in die Öffnung drücken, bis er einrastet. Er dichtet die Lautsprecherkammer ab."))
schritt(6,"Sensor einschieben und verriegeln",
 lambda:p("Die Platine links von vorn in die Nut schieben: **Chip nach außen** zu den Schlitzen, Lötpunkte nach vorn, Leitungen nach innen. Danach den Riegel mit den Zähnen zur Platine davor drücken, bis er einrastet. Die Zähne stehen zwischen den Adern."),
 lambda:bild(("sensor_schnitt.png","Schnitt von oben durch den Sensorplatz: links außen, unten das Display")),
 lambda:leg("Lüftungsschlitze in der Seitenwand","Messchip, zeigt nach außen","Platine","Lötpunkt auf der Vorderseite, flach gehalten","Leitung, geht von der Rückseite direkt in den Innenraum","Sensorriegel","Display, sichert den Riegel von vorn"),
 lambda:p("Zum Lösen den Riegel mit einer Pinzette am inneren Ende herausziehen. Der Riegel kann auch entfallen: Dann halten das Display und die Leitungen den Sensor in Position."))
schritt(7,"Leitungen verlegen und anstecken",
 lambda:bild(("innen.png","Blick von vorn ohne Display"),("foto_innen.jpg","Derselbe Bereich am echten Gerät, ohne Sensorriegel und noch ohne Kabelstopfen")),
 lambda:leg("Sensorriegel vor der Platine","Sensorleitungen","Kabelstopfen in der Durchführung","USB-C-Loch"),
 lambda:p("Sensor- und Lautsprecherstecker am Display anstecken. Die Leitungen flach in den 5 mm tiefen Freiraum legen, nicht auf den Rand. **Oben ist der Freiraum nur etwa 2 mm tief**, dort keine Leitungen verlegen."))
schritt(8,"Display einpressen",lambda:p("USB-Seite nach rechts, gerade ansetzen und gleichmäßig am Rand eindrücken, bis das Glas bündig mit der Front ist. Keine Leitung einklemmen. Zum Herausnehmen einen kleinen Saugheber verwenden."))
schritt(9,"Füße kleben",lambda:p("Die vier TPU-Füße in die Mulden im Boden kleben, Fase nach unten, mit doppelseitigem Klebeband oder TPU-tauglichem Kleber. Sie halten den Bassreflexkanal im Boden frei."))
schritt(10,"Anschließen und prüfen",
 lambda:p("Das USB-Kabel erst jetzt durch das Loch rechts einstecken. Das Netzteil muss **mindestens 2 A, besser 3 A** liefern (siehe Kapitel 8)."),
 lambda:ul("WLAN-Symbol wird grün","Innentemperatur und Luftfeuchte erscheinen oben links","**Testlauf** in Home Assistant einschalten: Ring, Farben, Klingel und Quittieren funktionieren","Ohne Ton ist der Lautsprecher still und bleibt kühl"))
bild(("foto_rechts.jpg","Fertig aufgebaut, USB-C auf der rechten Seite"))

kap("Liste aller Bauteile")
p("Alles, was für ein Gerät gebraucht wird. Die Druckdateien liegen im Ordner `CAD/Guition480_Gehaeuse/Druckteile`.")
h3("Kaufen: Elektronik")
tab(('Bild', 'Bauteil', 'Anzahl', 'Herkunft', 'Wo?'),
 ('![Display](klein_display.png)', '**Display** Guition ESP32-S3-4848S040, 4 Zoll, 480 × 480, mit Touch', '1', 'Kaufen', 'AliExpress, Suchbegriff `ESP32-S3-4848S040`; [Herstellerseite](https://www.guition.com/esp32-display-module/4-inch-esp32s3-display-module)'),
 ('![Sensorplatine SHT3x](klein_sensor.png)', '**Temperatur- und Feuchtesensor** SHT31 (SHT3x), Platine 10,5 × 13 mm, I²C', '1', 'Kaufen', '[Amazon (B0FPQRBJ64)](https://www.amazon.de/dp/B0FPQRBJ64)'),
 ('![Lautsprecher](klein_lautsprecher.png)', '**Lautsprecher** Ø 40 mm, 20 mm tief, 8 Ω, 3 W', '1', 'Kaufen', '[Amazon (B0DW5CZZM8)](https://www.amazon.de/dp/B0DW5CZZM8)'),
 ('![Netzteil](klein_netzteil.svg)', '**Netzteil** USB-C, 5 V, mindestens 2 A, besser 3 A, z. B. Raspberry Pi 15W USB-C Power Supply', '1', 'Kaufen', '[BerryBase](https://www.berrybase.de/offizielles-raspberry-pi-usb-c-netzteil-5-1v-3-0a-eu-schwarz); [Herstellerseite](https://www.raspberrypi.com/products/type-c-power-supply/)'),
 ('![Kabel mit 4-poligem Stecker](klein_kabel4.svg)', '**JST-Stecker 4-polig**, Rastermaß 1 mm, mit Kabel: für den Sensor', '1', 'Kaufen', 'Elektronikhandel, am besten **fertig vorgecrimpt** mit Kabel; Suchbegriff „JST SH 1,0 mm 4-polig mit Kabel“'),
 ('![Kabel mit 2-poligem Stecker](klein_kabel2.svg)', '**JST-Stecker 2-polig**, Rastermaß 1 mm, mit Kabel ca. 1 × 2 mm: für den Lautsprecher', '1', 'Kaufen', 'Elektronikhandel, am besten **fertig vorgecrimpt** mit Kabel; Suchbegriff „JST SH 1,0 mm 2-polig mit Kabel“'),
 ('![Isolierter Draht](klein_draht.svg)', '**Isolierter dünner Draht** für die 3,3-V-Brücke', '1 kurzes Stück', 'Kaufen', 'Elektronikhandel oder Restekiste'))
h3("Selbst drucken: Gehäuse")
tab(('Bild', 'Bauteil', 'Anzahl', 'Herkunft', 'Material und Datei'),
 ('![Ständer](klein_staender.png)', '**Ständer**', '1', 'Selbst drucken', 'PETG, `Staender.step`'),
 ('![Cover](klein_cover.png)', '**Cover** mit Lautsprechergitter', '1', 'Selbst drucken', 'PETG, `Cover.step`'),
 ('![Lautsprecher-Dichtung](klein_dichtung.png)', '**Lautsprecher-Dichtung**', '1', 'Selbst drucken', 'TPU, `Dichtung_LS_TPU.step`'),
 ('![Kabelstopfen](klein_kabelstopfen.png)', '**Kabelstopfen**', '1', 'Selbst drucken', 'TPU, `Kabelstopfen_TPU.step`'),
 ('![Sensorriegel](klein_sensorriegel.png)', '**Sensorriegel**, kann entfallen', '1', 'Selbst drucken', 'TPU, `Sensorriegel_TPU.step`'),
 ('![Fuß](klein_fuss.png)', '**Fuß**', '4', 'Selbst drucken', 'TPU, `Fuss_TPU.step`'))
h3("Kaufen: Verbrauchsmaterial")
tab(('Bild', 'Bauteil', 'Anzahl', 'Herkunft', 'Wo?'),
 ('![Filamentspule PETG](klein_petg.svg)', '**PETG-Filament** für Ständer und Cover', '1 Spule', 'Kaufen', '3D-Druck-Handel'),
 ('![Filamentspule TPU](klein_tpu.svg)', '**TPU-Filament** 85A–95A für Dichtung, Kabelstopfen, Sensorriegel und Füße', 'kleine Menge', 'Kaufen', '3D-Druck-Handel'),
 ('![Sekundenkleber](klein_kleber.svg)', '**Sekundenkleber** zum Festkleben des Covers', 'ein paar Tropfen', 'Kaufen', 'beliebig'),
 ('![Doppelseitiges Klebeband](klein_klebeband.svg)', '**Doppelseitiges Klebeband** oder TPU-tauglicher Kleber für die Füße', '4 kleine Stücke', 'Kaufen', 'beliebig'))
