# Wasserverbrauch Bad EG – Version 1

Stand: 25.11.2026, Firmware gebaut 17:50:17 (ESPHome 2026.11.0), vom Nutzer abgenommen.
Nachfolger: V2 mit Musik über Sendspin.

Die Anzeige zeigt die Weichwasser-Menge der laufenden Zapfung und den Durchfluss.
Wenn zu viel Wasser läuft, klingelt sie und lässt die Literzahl blinken. Ein Tippen
auf den Bildschirm quittiert, und die Quittung wird an Home Assistant gemeldet.

## Inhalt dieses Ordners

| Datei | Zweck |
|---|---|
| `esphome/wasserverbrauch-bad-eg.yaml` | ESPHome-Konfiguration V1 |
| `esphome/alarm_audio.h` | Eigener Audiotreiber (Piepton, Klingel) |

Kopie in HA: `/config/esphome/archive/wasserverbrauch-bad-eg.yaml.V1` und
`/config/esphome/archive/alarm_audio.h.V1`.
`secrets.yaml` gehört nicht in diesen Ordner. Die YAML holt WLAN, API-Schlüssel und
OTA-Passwort (`ota_wasserverbrauch_bad_eg`) aus den Secrets des ESPHome-Builders.

## Hardware

| Teil | Daten |
|---|---|
| Board | Guition ESP32-S3-4848S040, 16 MB Flash, 8 MB PSRAM (octal, 80 MHz) |
| Display | 4" 480×480, ST7701S, RGB-Schnittstelle, Pixeltakt 16 MHz |
| Touch | GT911, I²C SDA GPIO19 / SCL GPIO45 |
| Hintergrundlicht | GPIO38, LEDC 150 Hz |
| Verstärker | NS4168 (I²S, 2,5 W an 4 Ω, keine eigene Lautstärkeregelung), Lötbrücken R25–R27 → R21–R23 umgelötet |
| Audio-Pins | BCLK GPIO1, LRCLK GPIO2, DATA GPIO40 (per Pin-Rotationstest bestätigt) |
| Netzwerk | IP 192.0.2.10, Name `wasserverbrauch-bad-eg` |
| Strom | **Eigenes 5-V-Netzteil (≥ 2 A) nötig.** Am PC-USB bootet das Board mit Lautsprecher nicht. |

## Anzeige

- **Außenring:** Zapfmenge in drei gleich großen Dritteln 0–12 / 12–30 / 30–200 L.
  Farbe fließend: bis 9 L grün, 15–25 L gelb, ab 35 L rot.
- **Innenring:** Durchfluss 0–20 L/min (blau).
- **Mitte:** Titel „Wasserverbrauch“, große Literzahl, darunter „Liter“ und der Durchfluss.
- **Unten:** „Zum Quittieren tippen“ bzw. „Quittiert bei … L“.
- **Punkt oben rechts:** grün = HA verbunden, rot = keine Verbindung. Ohne HA bleiben
  die letzten Werte stehen.

## Datenquellen (aus Home Assistant)

| Entität | Bedeutung |
|---|---|
| `sensor.wasser_zapfmenge` | Menge der laufenden Zapfung (L) |
| `sensor.wasser_durchfluss` | Durchfluss (L/min), Grünbeck-Cloud |
| `input_boolean.wasser_zapfung_aktiv` | Zapfung läuft, startet den Dauer-Zähler, Ende setzt Alarm zurück |

## Alarm

- **Menge:** Ab „Ton ab“ (50 L) klingelt es. Die Lautstärke steigt von „Lautstärke Beginn“
  bis „Lautstärke maximal“ und ist ab „Volle Lautstärke ab“ (60 L) voll.
- **Dauer:** Läuft eine Zapfung länger als „Dauerfluss-Alarm nach“ (10 min), klingelt es
  ebenfalls. Die Lautstärke steigt dann über eine Minute an.
- **Ton:** Klingel E6/C6 im Wechsel (0,5 s Klingeln, 0,5 s Pause). Die Aussteuerung ist
  fest auf 30 % begrenzt (`audio_obergrenze`), bei „Lautstärke maximal“ 80 % also 24 %.
- **Bild:** Die große Literzahl blinkt gelb ↔ rot, 0,5 bis 2 Wechsel pro Sekunde, je lauter
  desto schneller. Der Hintergrund bleibt schwarz.
- **Quittieren:** Tippen irgendwo auf den Bildschirm. Ton und Blinken bleiben dann bis zum
  Ende der Zapfung aus.

## Quittungsprotokoll

Jede Quittung (außer im Testlauf) kommt in eine Warteschlange im Flash (bis 20 Einträge,
übersteht Stromausfall). Sobald HA verbunden ist, wird alle 5 s ein Eintrag als Ereignis
`esphome.wasser_quittung` gesendet:

| Feld | Inhalt |
|---|---|
| `menge_l` | Menge beim Quittieren, z. B. `52.5` |
| `grund` | `menge` oder `dauer` |
| `zeitpunkt` | Unix-Zeit (0 = Uhr war noch nicht gestellt) |
| `nachgereicht` | `ja`, wenn noch weitere Einträge warten |

In HA gibt es dafür noch keine Protokoll-Automation.

## Entitäten des Geräts in HA

| Name | Art | Standard |
|---|---|---|
| Ton ab | Zahl (L) | 50 |
| Volle Lautstärke ab | Zahl (L) | 60 |
| Lautstärke Beginn | Zahl (%) | 10 |
| Lautstärke maximal | Zahl (%) | 80 |
| Dauerfluss-Alarm nach | Zahl (min) | 10 |
| Helligkeit | Zahl (%) | 100 |
| Wasser-Alarm | Binärsensor (Problem) | – |
| Zuletzt quittiert bei | Sensor (L) | – |
| Quittungen nicht gemeldet | Textsensor | – |
| Piepton-Test | Schalter: 1 kHz, leise, endet nach 20 s | aus |
| Testlauf | Schalter: simuliert eine Zapfung bis 80 L in ca. 40 s | aus |

## Audio: warum ein eigener Treiber

ESPHomes `i2s_audio` + `rtttl` schaltet den I²S-Ausgang nach jedem Ton ab. Dann hängen
die Leitungen offen, und der NS4168 verstärkt Störungen und Gleichanteil. Die Folgen waren
Rauschen, ein Plopp beim Anstecken, warme Lautsprecherkabel und ein zerstörter Lautsprecher.
`alarm_audio.h` startet I²S beim Booten und lässt den Takt dauerhaft laufen (16 kHz,
16 bit, Stereo). In Pausen sendet er echte Stille, Lautstärkewechsel werden weich
übergeblendet.

## Flashen

1. YAML und `alarm_audio.h` nach `/config/esphome/` kopieren (SSH, `sudo tee`).
2. Im ESPHome-Builder „Wasserverbrauch Bad EG“ → Installieren → **Im Netzwerk**.
   Der Build läuft ausgelagert auf einem PC.
3. Alternativ per USB-C (CH340, COM6): `firmware/wasserverbrauch-bad-eg-V1.factory.bin` ab 0x0.
   Beim USB-Flash den Lautsprecher abziehen oder das externe Netzteil nutzen.

## Bekannte offene Punkte von V1

- Die ESPHome-Integration des Geräts ist in HA deaktiviert (Eintrag heißt noch „tester“).
  Ohne sie bekommt das Display keine Live-Werte, und die Quittungen kommen nicht in HA an.
- Die HA-Automation für das Quittungsprotokoll fehlt.
- Die Test-Helfer `input_number.wasser_testwert_zapfmenge` und
  `sensor.wasser_testwert_zapfmenge_sensor` gibt es noch.
- Die Panel-Sensoren (SHT3x, BH1750, VL53L0X) sind nicht eingebaut. Ihre alten Pins
  GPIO1/2 belegt jetzt das Audio.
