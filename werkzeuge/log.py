"""Liest das Log des Displays mit, optional nach einem Schaltbefehl.

Aufruf:  python log.py <Schalter|-> <Regex-Filter> <Sekunden>
Beispiele:
  python log.py Testlauf "speaker_media_player|\[E\]|\[W\]" 50
  python log.py - "\[E\]|\[W\]" 10        (nur mitlesen)
Der Schalter wird eingeschaltet (z. B. "Testlauf", "Piepton-Test").
"""
import asyncio
import re
import sys

import aioesphomeapi

from display_api import log_text, verbinden


async def main():
    schalter, muster, dauer = sys.argv[1], sys.argv[2], float(sys.argv[3])
    c = await verbinden()
    entitaeten, _ = await c.list_entities_services()

    def ausgabe(m):
        t = log_text(m)
        if re.search(muster, t):
            print(t, flush=True)

    c.subscribe_logs(ausgabe, log_level=aioesphomeapi.LogLevel.LOG_LEVEL_VERBOSE, dump_config=True)
    if schalter != "-":
        e = next(x for x in entitaeten if getattr(x, "name", "") == schalter)
        await asyncio.sleep(2)
        c.switch_command(e.key, True)
        print("->", schalter, "an", flush=True)
    await asyncio.sleep(dauer)
    await c.disconnect()


asyncio.run(main())
