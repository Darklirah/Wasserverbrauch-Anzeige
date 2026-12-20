"""Schaltet einen Schalter des Displays ein oder aus.

Aufruf:  python schalter.py <Name> <on|off>
Beispiel: python schalter.py Testmodus off
"""
import asyncio
import sys

from display_api import verbinden


async def main():
    name, an = sys.argv[1], sys.argv[2] == "on"
    c = await verbinden()
    entitaeten, _ = await c.list_entities_services()
    e = next(x for x in entitaeten if getattr(x, "name", "") == name)
    c.switch_command(e.key, an)
    print(f"{name} -> {'an' if an else 'aus'}")
    await asyncio.sleep(1)
    await c.disconnect()


asyncio.run(main())
