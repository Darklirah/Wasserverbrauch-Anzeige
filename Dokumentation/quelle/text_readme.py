SPRACHE="de"; TITEL="Wasserverbrauch-Anzeige / Water Usage Display"
UNTER="Tischgerät fürs Bad mit ESP32-S3 und Home Assistant · Bathroom tabletop device with ESP32-S3 and Home Assistant"
ANDERE=(None,None)

kap("Deutsch")
p("Die Anzeige zeigt beim Duschen und Zapfen **live, wie viel Wasser schon gelaufen ist**, und klingelt, wenn es zu viel wird oder zu lange läuft. Fließt kein Wasser, ist sie Bad-Uhr, Wetteranzeige, Thermometer und Musikplayer.")
bild(("foto_vorn.jpg","Das fertige Gerät / The finished device"),("anzeige_wasser.jpg","Wasserseite / Water page"),("anzeige_musik.jpg","Musikseite / Music page"))
p("**[Ausführliche Projektbeschreibung](Dokumentation/Projektbeschreibung.md)** mit Funktionen, Maßen, Hinweisen zum 3D-Druck und Zusammenbau. Auch [als Webseite nach Kapiteln](https://darklirah.github.io/Wasserverbrauch-Anzeige/Dokumentation/Projektbeschreibung.html).")
h3("Was man braucht")
ul("Guition ESP32-S3-4848S040 (4 Zoll, 480 × 480), Lautsprecher Ø 40 mm (8 Ω, 3 W), SHT31-Sensorplatine","3D-Drucker mit PETG und TPU","Home Assistant mit ESPHome, für die Musik zusätzlich Music Assistant","Einen Sensor für den Wasserdurchfluss, hier die Enthärtungsanlage Grünbeck softliQ")
h3("Firmware aufspielen")
leg("Den Ordner `esphome` in den eigenen ESPHome-Ordner kopieren.","Eine `secrets.yaml` mit den Einträgen unten anlegen.","In `wasserverbrauch-bad-eg.yaml` oben unter `substitutions` die Adressen und Entitäten anpassen.","Beim ersten Mal über USB flashen, danach geht es über WLAN.")
code('wifi_ssid: "..."\nwifi_password: "..."\napi_encryption_key: "..."           # 32 Byte, Base64\nota_wasserverbrauch_bad_eg: "..."\nOTA_Secret: "..."                   # nur / only: wasserverbrauch-bad-og.yaml')
h3("Was Home Assistant liefern muss")
p("Diese Entitäten sind nicht Teil des Projekts und müssen in Home Assistant vorhanden sein. Die Namen lassen sich in `substitutions` ändern.")
tab(("Entität","Inhalt"),
 ("`sensor.wasser_zapfmenge`","Menge der laufenden Zapfung in L"),("`sensor.wasser_durchfluss`","Durchfluss in L/min"),("`input_boolean.wasser_zapfung_aktiv`","an, solange Wasser läuft"),
 ("`weather.forecast_home`","aktuelles Wetter"),("`sensor.…_wetter_vorhersage`","Attribute `heute`, `tag1` bis `tag3` als Text: Wochentag, Zustand, Höchst-, Tiefstwert und Regen in mm, getrennt durch senkrechte Striche"),
 ("`sensor.…_musikauswahl`","Attribute `radio` und `listen`, je Zeile Name und URI, getrennt durch einen senkrechten Strich"),("`input_select.…_klingelton`","Dateiname des Klingeltons"),("`media_player.…_lautsprecher_2`","Music-Assistant-Player dieses Geräts"))
h3("Ordner")
tab(("Ordner","Inhalt"),("`esphome`","aktuelle Firmware für zwei Geräte (Bad EG, Bad OG) und Testprogramme"),("`CAD/Guition480_Gehaeuse`","Gehäusemodell in build123d und STEP-Druckdateien"),("`Dokumentation`","Projektbeschreibung auf Deutsch und Englisch, Bilder und Quelltext dazu"),("`werkzeuge`","Python-Skripte zum Testen der Geräte"),("`V1`","erste Version ohne Musik"))
h3("Lizenz")
p("[MIT-Lizenz](LICENSE). Ausgenommen sind die auf den Fotos sichtbaren Albumcover und Senderlogos, sie gehören ihren Rechteinhabern.")

kap("English")
p("The display shows **live how much water has already flowed** while you shower or run a tap, and rings when it gets too much or runs for too long. When no water is flowing, it is a bathroom clock, weather display, thermometer and music player.")
p("**[Detailed project description](Dokumentation/Projektbeschreibung_EN.md)** covering functions, dimensions, 3D printing notes and assembly. Also available [as a website, chapter by chapter](https://darklirah.github.io/Wasserverbrauch-Anzeige/Dokumentation/Projektbeschreibung_EN.html). The texts on the device and the comments in the code are in German.")
h3("What you need")
ul("Guition ESP32-S3-4848S040 (4 inch, 480 × 480), Ø 40 mm speaker (8 Ω, 3 W), SHT31 sensor board","3D printer with PETG and TPU","Home Assistant with ESPHome, plus Music Assistant for the music","A sensor for the water flow rate, here the Grünbeck softliQ water softener")
h3("Flashing the firmware")
leg("Copy the `esphome` folder into your own ESPHome folder.","Create a `secrets.yaml` with the entries listed in the German section above.","Adjust the addresses and entities at the top of `wasserverbrauch-bad-eg.yaml` under `substitutions`.","Flash via USB the first time; after that it works over Wi-Fi.")
h3("What Home Assistant has to provide")
p("These entities are not part of the project and must exist in Home Assistant. The names can be changed in `substitutions`.")
tab(("Entity","Content"),
 ("`sensor.wasser_zapfmenge`","Amount of the current draw in L"),("`sensor.wasser_durchfluss`","Flow rate in L/min"),("`input_boolean.wasser_zapfung_aktiv`","on while water is running"),
 ("`weather.forecast_home`","Current weather"),("`sensor.…_wetter_vorhersage`","Attributes `heute` (today), `tag1` to `tag3` as text: weekday, condition, high, low and rain in mm, separated by vertical bars"),
 ("`sensor.…_musikauswahl`","Attributes `radio` and `listen` (playlists), one name and URI per line, separated by a vertical bar"),("`input_select.…_klingelton`","File name of the ringtone"),("`media_player.…_lautsprecher_2`","Music Assistant player of this device"))
h3("Folders")
tab(("Folder","Content"),("`esphome`","Current firmware for two devices (ground floor and upper floor bathroom) and test programs"),("`CAD/Guition480_Gehaeuse`","Case model in build123d and STEP print files"),("`Dokumentation`","Project description in German and English, images and their sources"),("`werkzeuge`","Python scripts for testing the devices"),("`V1`","First version without music"))
h3("License")
p("[MIT License](LICENSE). This does not cover the album covers and station logos visible in the photos; they belong to their respective owners.")
