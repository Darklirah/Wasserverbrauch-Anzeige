# Werkzeuge – Wasserverbrauch Bad EG

Testskripte für das Display „Wasserverbrauch Bad EG“ (Guition 4848S040, IP 192.0.2.10).
Sie sprechen das Display direkt über die ESPHome-API an, auch wenn HA gerade nicht verbunden ist.

## Voraussetzungen

- Python mit `aioesphomeapi`, zum Beispiel aus dem venv des Wecker-Projekts:
  `Smart-Wecker-Crow/.esphome-venv/Scripts/python.exe`
- SSH-Schlüssel `~/.ssh/ha_config` für `hassio@homeassistant.local`

Der API-Schlüssel wird bei **jedem** Aufruf per SSH aus `/config/esphome/secrets.yaml` gelesen.
Er liegt also nie in diesem Ordner und kann nicht versehentlich ins Gitea gelangen.

## Skripte

| Skript | Aufruf | Zweck |
|---|---|---|
| `info.py` | `python info.py` | Name, ESPHome-Version, Kompilierzeit. Zeigt nach einem OTA-Update, ob die neue Firmware läuft. |
| `log.py` | `python log.py <Schalter\|-> "<Regex>" <Sekunden>` | Log mitlesen, optional vorher einen Schalter einschalten. Beispiel: `python log.py Testlauf "speaker_media_player\|\[E\]\|\[W\]" 50` |
| `schalter.py` | `python schalter.py <Name> <on\|off>` | Schalter des Displays setzen, z. B. `python schalter.py Testmodus off` |
| `toene.py` | `python toene.py ../esphome/sounds` | Erzeugt `klingel.wav` und `piepton.wav` (48 kHz, mono, 16 bit) |
| `display_api.py` | – | Gemeinsamer Teil: Verbindung und Schlüssel |

Schalternamen auf dem Display: `Testlauf`, `Piepton-Test`, `Testmodus`, `Display gedimmt`.

## Klingeltöne: immer 48 kHz

Alle Tondateien für die Displays sollen **48 kHz** Abtastrate haben, eingebaute WAVs genauso wie hochgeladene MP3s.
Musik und Standard-Klingel laufen mit 48 kHz; Töne mit anderer Rate (z. B. 44,1 kHz) blieben am 20.12.2026 stumm.
Größe höchstens 500 KB, sonst wird der Ton gekürzt.
