"""Zeigt Name, ESPHome-Version und Kompilierzeit der laufenden Firmware.

Aufruf:  python info.py
Damit sieht man nach einem OTA-Update, ob die neue Firmware laeuft.
"""
import asyncio

from display_api import verbinden


async def main():
    c = await verbinden()
    i = await c.device_info()
    print(i.name, i.esphome_version, i.compilation_time)
    await c.disconnect()


asyncio.run(main())
