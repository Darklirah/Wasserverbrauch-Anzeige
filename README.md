# Wasserverbrauch-Anzeige / Water Usage Display

Tischgerät fürs Bad mit ESP32-S3 und Home Assistant · Bathroom tabletop device with ESP32-S3 and Home Assistant

## Deutsch

Die Anzeige zeigt beim Duschen und Zapfen **live, wie viel Wasser schon gelaufen ist**, und klingelt, wenn es zu viel wird oder zu lange läuft. Fließt kein Wasser, ist sie Bad-Uhr, Wetteranzeige, Thermometer und Musikplayer.

![Das fertige Gerät / The finished device](Dokumentation/bilder/foto_vorn.jpg)
*Das fertige Gerät / The finished device*

![Wasserseite / Water page](Dokumentation/bilder/anzeige_wasser.jpg)
*Wasserseite / Water page*

![Musikseite / Music page](Dokumentation/bilder/anzeige_musik.jpg)
*Musikseite / Music page*

**[Ausführliche Projektbeschreibung](Dokumentation/Projektbeschreibung.md)** mit Funktionen, Maßen, Hinweisen zum 3D-Druck und Zusammenbau. Auch [als Webseite nach Kapiteln](https://darklirah.github.io/Wasserverbrauch-Anzeige/Dokumentation/Projektbeschreibung.html).


### Was man braucht

- Guition ESP32-S3-4848S040 (4 Zoll, 480 × 480), Lautsprecher Ø 40 mm (8 Ω, 3 W), SHT31-Sensorplatine
- 3D-Drucker mit PETG und TPU
- Home Assistant mit ESPHome, für die Musik zusätzlich Music Assistant
- Einen Sensor für den Wasserdurchfluss, hier die Enthärtungsanlage Grünbeck softliQ


### Firmware aufspielen

1. Den Ordner `esphome` in den eigenen ESPHome-Ordner kopieren.
2. Eine `secrets.yaml` mit den Einträgen unten anlegen.
3. In `wasserverbrauch-bad-eg.yaml` oben unter `substitutions` die Adressen und Entitäten anpassen.
4. Beim ersten Mal über USB flashen, danach geht es über WLAN.

```yaml
wifi_ssid: "..."
wifi_password: "..."
api_encryption_key: "..."           # 32 Byte, Base64
ota_wasserverbrauch_bad_eg: "..."
OTA_Secret: "..."                   # nur / only: wasserverbrauch-bad-og.yaml
```


### Was Home Assistant liefern muss

Diese Entitäten sind nicht Teil des Projekts und müssen in Home Assistant vorhanden sein. Die Namen lassen sich in `substitutions` ändern.

| Entität | Inhalt |
|---|---|
| `sensor.wasser_zapfmenge` | Menge der laufenden Zapfung in L |
| `sensor.wasser_durchfluss` | Durchfluss in L/min |
| `input_boolean.wasser_zapfung_aktiv` | an, solange Wasser läuft |
| `weather.forecast_home` | aktuelles Wetter |
| `sensor.…_wetter_vorhersage` | Attribute `heute`, `tag1` bis `tag3` als Text: Wochentag, Zustand, Höchst-, Tiefstwert und Regen in mm, getrennt durch senkrechte Striche |
| `sensor.…_musikauswahl` | Attribute `radio` und `listen`, je Zeile Name und URI, getrennt durch einen senkrechten Strich |
| `input_select.…_klingelton` | Dateiname des Klingeltons |
| `media_player.…_lautsprecher_2` | Music-Assistant-Player dieses Geräts |


### Ordner

| Ordner | Inhalt |
|---|---|
| `esphome` | aktuelle Firmware für zwei Geräte (Bad EG, Bad OG) und Testprogramme |
| `CAD/Guition480_Gehaeuse` | Gehäusemodell in build123d und STEP-Druckdateien |
| `Dokumentation` | Projektbeschreibung auf Deutsch und Englisch, Bilder und Quelltext dazu |
| `werkzeuge` | Python-Skripte zum Testen der Geräte |
| `V1` | erste Version ohne Musik |


### Lizenz

[MIT-Lizenz](LICENSE). Ausgenommen sind die auf den Fotos sichtbaren Albumcover und Senderlogos, sie gehören ihren Rechteinhabern.


## English

The display shows **live how much water has already flowed** while you shower or run a tap, and rings when it gets too much or runs for too long. When no water is flowing, it is a bathroom clock, weather display, thermometer and music player.

**[Detailed project description](Dokumentation/Projektbeschreibung_EN.md)** covering functions, dimensions, 3D printing notes and assembly. Also available [as a website, chapter by chapter](https://darklirah.github.io/Wasserverbrauch-Anzeige/Dokumentation/Projektbeschreibung_EN.html). The texts on the device and the comments in the code are in German.


### What you need

- Guition ESP32-S3-4848S040 (4 inch, 480 × 480), Ø 40 mm speaker (8 Ω, 3 W), SHT31 sensor board
- 3D printer with PETG and TPU
- Home Assistant with ESPHome, plus Music Assistant for the music
- A sensor for the water flow rate, here the Grünbeck softliQ water softener


### Flashing the firmware

1. Copy the `esphome` folder into your own ESPHome folder.
2. Create a `secrets.yaml` with the entries listed in the German section above.
3. Adjust the addresses and entities at the top of `wasserverbrauch-bad-eg.yaml` under `substitutions`.
4. Flash via USB the first time; after that it works over Wi-Fi.


### What Home Assistant has to provide

These entities are not part of the project and must exist in Home Assistant. The names can be changed in `substitutions`.

| Entity | Content |
|---|---|
| `sensor.wasser_zapfmenge` | Amount of the current draw in L |
| `sensor.wasser_durchfluss` | Flow rate in L/min |
| `input_boolean.wasser_zapfung_aktiv` | on while water is running |
| `weather.forecast_home` | Current weather |
| `sensor.…_wetter_vorhersage` | Attributes `heute` (today), `tag1` to `tag3` as text: weekday, condition, high, low and rain in mm, separated by vertical bars |
| `sensor.…_musikauswahl` | Attributes `radio` and `listen` (playlists), one name and URI per line, separated by a vertical bar |
| `input_select.…_klingelton` | File name of the ringtone |
| `media_player.…_lautsprecher_2` | Music Assistant player of this device |


### Folders

| Folder | Content |
|---|---|
| `esphome` | Current firmware for two devices (ground floor and upper floor bathroom) and test programs |
| `CAD/Guition480_Gehaeuse` | Case model in build123d and STEP print files |
| `Dokumentation` | Project description in German and English, images and their sources |
| `werkzeuge` | Python scripts for testing the devices |
| `V1` | First version without music |


### License

[MIT License](LICENSE). This does not cover the album covers and station logos visible in the photos; they belong to their respective owners.

## Hinweis / Note

Fertige Firmware-Dateien fehlen hier absichtlich, weil sie die WLAN-Zugangsdaten enthalten würden. Bitte selbst mit ESPHome kompilieren. Die Adresse 192.0.2.10 ist ein Platzhalter für das eigene Gerät.

Ready-made firmware files are deliberately not included because they would contain the Wi-Fi credentials. Please compile them yourself with ESPHome. The address 192.0.2.10 is a placeholder for your own device.
