"""Erzeugt die eingebetteten Klangdateien der Firmware (esphome/sounds/).

Aufruf:  python toene.py ../esphome/sounds
  klingel.wav  - E6/C6 im Wechsel alle 62,5 ms fuer 0,5 s, dann 0,5 s Pause
  piepton.wav  - 1 kHz, 250 ms an, 250 ms aus (Piepton-Test)
48 kHz, mono, 16 bit, Aussteuerung 0,9. Lautstaerke regelt die Firmware.
"""
import math
import struct
import sys
import wave

R = 48000


def schreibe(name, werte):
    with wave.open(name, "wb") as w:
        w.setnchannels(1)
        w.setsampwidth(2)
        w.setframerate(R)
        w.writeframes(b"".join(struct.pack("<h", int(max(-1, min(1, v)) * 32767)) for v in werte))


def ton(muster, dauer, amp=0.9):
    """muster(t) -> Frequenz oder 0. Phase laeuft durch, 3 ms weiches Ein-/Ausblenden."""
    out, phase, pegel = [], 0.0, 0.0
    for i in range(int(R * dauer)):
        f = muster(i / R)
        ziel = amp if f else 0.0
        pegel += (ziel - pegel) * (1 - math.exp(-1 / (0.003 * R)))
        if f:
            phase += 2 * math.pi * f / R
        out.append(math.sin(phase) * pegel)
    return out


ziel = sys.argv[1] if len(sys.argv) > 1 else "."
schreibe(ziel + "/klingel.wav",
         ton(lambda t: 0 if t >= 0.5 else (1318.5 if int(t / 0.0625) % 2 == 0 else 1046.5), 1.0))
schreibe(ziel + "/piepton.wav", ton(lambda t: 1000 if t < 0.25 else 0, 0.5))
print("klingel.wav und piepton.wav geschrieben nach", ziel)
