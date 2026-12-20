"""Gemeinsamer Teil der Testskripte fuer das Display "Wasserverbrauch Bad EG".

Verbindet sich ueber die ESPHome-API (aioesphomeapi) mit dem Display.
Der API-Schluessel wird bei jedem Aufruf per SSH aus den Secrets des
ESPHome-Builders in HA gelesen - er liegt also NIE in diesem Ordner.
"""
import re
import subprocess

import aioesphomeapi

DISPLAY_IP = "192.0.2.10"
HA_SSH = ["ssh", "-i", "~/.ssh/ha_config", "hassio@homeassistant.local"]


def api_schluessel() -> str:
    """Liest api_encryption_key aus /config/esphome/secrets.yaml (per SSH)."""
    ausgabe = subprocess.run(
        HA_SSH + ["sudo grep '^api_encryption_key' /config/esphome/secrets.yaml"],
        capture_output=True, text=True, check=True,
    ).stdout
    m = re.match(r"\s*api_encryption_key\s*:\s*(.+)", ausgabe)
    if not m:
        raise SystemExit("api_encryption_key nicht in den HA-Secrets gefunden")
    return m.group(1).strip().strip('"').strip("'")


async def verbinden() -> aioesphomeapi.APIClient:
    client = aioesphomeapi.APIClient(DISPLAY_IP, 6053, None, noise_psk=api_schluessel())
    await client.connect(login=True)
    return client


def log_text(meldung) -> str:
    t = meldung.message.decode("utf-8", "replace") if isinstance(meldung.message, bytes) else str(meldung.message)
    return re.sub(r"\x1b\[[0-9;]*m", "", t)
