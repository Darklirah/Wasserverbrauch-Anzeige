"""Prüfung und Anzeige der SHT31-Befestigung (Variante B2, 19.12.2026; Geometrie in guition480.py): Platine wird VOR dem Display von vorn in eine Tasche hinter der linken Wand
geschoben und mit einem TPU-Riegel gesichert (seit dem Bruch des Federarms im Probedruck). Außen nur vier Schlitze. Die linke Mulde ist dafür vorn 10,8 mm kürzer.

Front-Koordinaten: u quer (links negativ), v Front hinauf, w Tiefe hinter der Glasfront.
Maße der Platine vom Nutzer (Blick auf den Chip, Anschlüsse unten): Chip 6 mm vom linken Rand, 2 mm vom rechten,
3,4 mm von oben; Leiterplatte 1,52 mm, gesamt 3,5 mm. Lage hier: Anschlüsse nach vorn, Chip nach außen/oben.
"""
import sys
from build123d import Box, Pos, Polygon, Plane, BuildSketch, extrude, export_step, Vector

sys.argv = [sys.argv[0]] + [a for a in sys.argv[1:] if a != "--bestand"]
import guition480 as g
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[4] / "3D-Modelle Sensoren"))
from SHT3xx import sht3xx

from guition480 import (PL_T, UA, UI, V0, V1, W0, quader_front as k, kabelstopfen, sensorriegel)


def platine():
    """SHT3xx-Modell in Einbaulage: Anschlüsse nach vorn, Chip nach außen."""
    f = g.ebene_front(W0)
    return Plane(origin=f.from_local_coords((UA, V0, 0)), x_dir=f.y_dir, z_dir=(-1, 0, 0)).location * sht3xx()


def summe(x):
    return sum(s.volume for s in x.solids()) if x else 0


if __name__ == "__main__":
    st, grund = g.staender()
    cv = g.cover(grund)
    m = platine()
    print("Staender %.1f cm3" % (st.volume / 1000))
    ks = kabelstopfen()
    print("Kabelstopfen %.2f cm3, Übermaß in der Wand %.1f mm3" % (ks.volume / 1000, summe(st & ks)))
    from build123d import Compound
    m_teile = []
    f = g.ebene_front(W0)
    ort = Plane(origin=f.from_local_coords((UA, V0, 0)), x_dir=f.y_dir, z_dir=(-1, 0, 0)).location
    for c in sht3xx().children:
        x = Compound([s.moved(ort) for s in c.solids()]); x.label, x.color = c.label, c.color
        m_teile.append(x)
    for t in m_teile:
        print("Kollision %s/Staender: %.3f mm3" % (t.label, sum(summe(st & s) for s in t.solids())))
    rg = sensorriegel()
    d = k(-g.GB / 2, g.GB / 2, g.RAND_U + g.PASS, g.RAND_U + g.PASS + g.GB, 0, g.GT)
    print("Riegel %.2f cm3 | Übermaß im Ständer %.2f mm3 | Druck auf Platine %.2f mm3 | Display %.3f mm3"
          % (rg.volume / 1000, summe(st & rg), sum(summe(rg & x) for x in m.solids()), summe(rg & d)))
    for i in range(4):      # Adern Ø 1,2: außen am Lötpunkt nach vorn, dann vor der Kante nach innen in den Freiraum
        v = (V0 + V1) / 2 + (i - 1.5) * 2.54
        ader = k(UA - 1.25, UA - 0.05, v - 0.6, v + 0.6, 15.5, 18.0) + k(UA - 1.25, -38.0, v - 0.6, v + 0.6, 15.5, 16.7)
        print("Ader %d: Ständer %.3f, Riegel %.3f mm3" % (i + 1, summe(st & ader), summe(rg & ader)))
    # Einschieben: Platine schrittweise nach vorn versetzt, jetzt ohne Haken: überall 0 erwartet
    n = g.ebene_front(0).z_dir
    for d in (2, 5, 9, 13):
        print("Einschieben, %2d mm vor Endlage: %.2f mm3" % (d, sum(summe(st & s.moved(Pos(*(n * d)))) for s in m.solids())))
    print("Kollision Cover/Staender: %.3f mm3" % summe(st & cv))
    if "--zeigen" in sys.argv:
        from ocp_viewer import show, Camera
        from build123d import scale
        # vergrößerter Ausschnitt 3:1, oben auf Chiphöhe aufgeschnitten
        det = st & k(-48, -34, 50, 70.2, -2, 42)
        um = g.ebene_front(22).from_local_coords((-41, 62, 0))
        def gross(x):
            return Pos(-110, 20, 60) * scale(Pos(*(um * -1)) * x, 3)
        teile = [st, cv, m, ks, rg, gross(det), gross(rg)]
        namen = ["Staender", "Cover", "SHT3xx", "Kabelstopfen_TPU", "Sensorriegel_TPU", "Ausschnitt_3x", "3x_Riegel"]
        farben = ["#f2b630", "#5b9bd5", None, "#333333", "#333333", "#f2b630", "#333333"]
        for t in m_teile:
            c = gross(Compound(t.solids())); c.label = t.label
            teile.append(c); namen.append("3x_" + t.label); farben.append(t.color)
        port = int(sys.argv[sys.argv.index("--port") + 1]) if "--port" in sys.argv else 3939
        show(*teile, names=namen, colors=farben, reset_camera=Camera.LEFT if "--links" in sys.argv else Camera.RESET, port=port)
