"""Stoppt die Wiedergabe direkt am Display (ESPHome-API), z. B. vor einem OTA.

Aufruf:  python musik_stop.py
"""
import asyncio

import aioesphomeapi

from display_api import verbinden


async def main():
    c = await verbinden()
    entitaeten, _ = await c.list_entities_services()
    for e in entitaeten:
        if isinstance(e, aioesphomeapi.MediaPlayerInfo):
            c.media_player_command(e.key, command=aioesphomeapi.MediaPlayerCommand.STOP)
            print("Stop an", e.name)
    await asyncio.sleep(2)
    await c.disconnect()


asyncio.run(main())
