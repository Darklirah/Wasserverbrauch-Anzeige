"""Eingebaute Teile in Einbaulage, für die Gesamtansicht (guition480.py --zeigen) und die Baugruppe, nicht zum Drucken.

Aufruf:  py bauteile.py   speichert die ganze Baugruppe als ../Gehäuse_assembly.step

Display:      Außenmaße und USB-Lage gemessen, Bildfläche 4 Zoll; Rückseite vereinfacht (ohne Platine und Stecker).
Lautsprecher: Ø 40 x 20 mm; Rand, Korb und Magnet vereinfacht (Schätzmaße wie in pruefen_exportieren.attrappen).
SHT3x:        genaues Modell aus "3D-Modelle Sensoren/SHT3xx.py".
"""
import sys
from pathlib import Path
from build123d import Axis, Box, Circle, Color, Compound, Cone, Cylinder, Plane, Pos, RectangleRounded, Rot, export_step, extrude
import guition480 as g
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "3D-Modelle Sensoren"))
from SHT3xx import sht3xx

GLAS_T, BILD = 1.2, 71.9          # Glasdicke geschätzt; Bildfläche 4 Zoll, quadratisch


def gruppe(name, teile):
    """teile: (Name, Form, Farbe) -> Baugruppe mit Farben"""
    kinder = []
    for n, f, farbe in teile:
        c = Compound(list(f.solids()))
        c.label, c.color = n, Color(farbe)
        kinder.append(c)
    return Compound(label=name, children=kinder)


def display():
    e = g.ebene_front(0)
    m = e * Pos(0, g.RAND_U + g.PASS + g.GB / 2, 0)

    def platte(b, r, w0, w1):
        return m * Pos(0, 0, -w1) * extrude(RectangleRounded(b, b, r), amount=w1 - w0)
    bild = platte(BILD, 0.5, 0, 0.05)
    glas = platte(g.GB - 1.0, 2.5, 0, GLAS_T) - bild
    rahmen = platte(g.GB, 3.0, 0, g.GT) - platte(g.GB - 1.0, 2.5, 0, GLAS_T)
    # USB-Buchse 9 x 3,2 mm in der rechten Wand, lange Seite die Front hinauf
    def usb(b, h, r, x0, x1):
        k = Pos(0, 0, x0) * extrude(RectangleRounded(h, b, r), amount=x1 - x0)
        return m * Pos(0, -g.GB / 2 + g.USB_V, -g.USB_W) * Rot(0, 90, 0) * k
    x = g.GB / 2
    loch = usb(9.4, 3.6, 1.7, x - 7.4, x + 1)
    buchse = usb(9.0, 3.2, 1.5, x - 7.3, x - 0.1) - usb(8.4, 2.6, 1.2, x - 6.0, x)
    return gruppe("Display_Guition480", [("Gehaeuse", rahmen - loch, "#3a3a3a"), ("Glas", glas, "#101010"),
                                         ("Bild", bild, "#1f4e79"), ("USB_C", buchse, "#c8c8c8")])


def lautsprecher():
    r, t, kr = g.LS_D / 2, g.LS_RAND_T, g.LS_KORB_D / 2
    z = -g.DRUCK_H
    rand = Pos(0, 0, z - t / 2) * (Cylinder(r, t) - Cylinder(kr - 1.5, t))
    korb = Pos(0, 0, z - t - 4) * Cone(13, kr - 0.5, 8)
    korb -= Pos(0, 0, z - t - 3) * Cone(10, kr - 1.5, 6)
    membran = Pos(0, 0, z - t - 2.5) * (Cone(6, kr - 1.5, 5) - Pos(0, 0, 0.6) * Cone(5.5, kr - 1.5, 5))
    kappe = Pos(0, 0, z - t - 4.2) * Cylinder(6, 1.2)
    h = g.LS_T - t - 8
    magnet = Pos(0, 0, z - t - 8 - h / 2) * Cylinder(13, h)
    o = g.ebene_rueck(0).location
    return gruppe("Lautsprecher", [("Rand", o * rand, "#8c8c8c"), ("Korb", o * korb, "#6f6f6f"),
                                   ("Membran", o * membran, "#1c1c1c"), ("Kappe", o * kappe, "#2a2a2a"),
                                   ("Magnet", o * magnet, "#b0b0b0")])


def sensor():
    f = g.ebene_front(g.W0)
    ort = Plane(origin=f.from_local_coords((g.UA, g.V0, 0)), x_dir=f.y_dir, z_dir=(-1, 0, 0)).location
    teile = []
    for c in sht3xx().children:
        x = Compound([s.moved(ort) for s in c.solids()])
        x.label, x.color = c.label, c.color
        teile.append(x)
    return Compound(label="SHT3x", children=teile)


def baugruppe():
    """Alle Teile in Einbaulage als eine benannte, farbige Baugruppe."""
    st, grund = g.staender()
    kinder = []
    for n, teile, farbe in (("Staender", [st], "#f2b630"), ("Cover", [g.cover(grund)], "#5b9bd5"),
                            ("Dichtung_TPU", [g.dichtung()], "#333333"), ("Kabelstopfen_TPU", [g.kabelstopfen()], "#d03030"),
                            ("Sensorriegel_TPU", [g.sensorriegel()], "#d03030"),
                            *(("Fuss_TPU_%d" % i, [f], "#333333") for i, f in enumerate(g.fuesse(), 1))):
        c = Compound([s for t in teile for s in t.solids()])
        c.label, c.color = n, Color(farbe)
        kinder.append(c)
    return Compound(label="Gehäuse_assembly", children=kinder + [display(), lautsprecher(), sensor()])


if __name__ == "__main__":        # py bauteile.py  -> ../Gehäuse_assembly.step
    ziel = Path(__file__).resolve().parent.parent / "Gehäuse_assembly.step"
    export_step(baugruppe(), str(ziel))
    print("geschrieben:", ziel.name, ziel.stat().st_size // 1024, "kB")
