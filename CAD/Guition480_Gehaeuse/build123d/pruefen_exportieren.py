"""Prüft das build123d-Modell und exportiert die Druckteile als STEP in Drucklage nach ../Druckteile.

  py pruefen_exportieren.py             nur prüfen (Überschneidungen, Überhänge)
  py pruefen_exportieren.py --export    zusätzlich STEP schreiben (überschreibt die Dateien in Druckteile)
  py pruefen_exportieren.py --export --proben   auch die Probestücke und das Testmodell schreiben
"""
import math
import sys
from pathlib import Path

ARGS = sys.argv[1:]
EXPORT = "--export" in ARGS
sys.argv = sys.argv[:1]
from build123d import Axis, Box, Circle, Compound, Cone, Cylinder, Plane, Pos, RectangleRounded, export_step, extrude, import_step
import guition480 as g

ZIEL = Path(__file__).resolve().parent.parent / "Druckteile"


def summe(x):
    return sum(s.volume for s in x.solids()) if x else 0


def attrappen():
    e = g.ebene_front(0)
    d = extrude(e * Pos(0, g.RAND_U + g.PASS + g.GB / 2, 0) * RectangleRounded(g.GB, g.GB, 3.0), amount=g.GT,
                dir=tuple(-e.z_dir))
    r, t, kr = g.LS_D / 2, g.LS_RAND_T, g.LS_KORB_D / 2
    z = -g.DRUCK_H
    ls = Pos(0, 0, z - t / 2) * Cylinder(r, t) + Pos(0, 0, z - t - 4) * Cone(13, kr, 8)
    ls += Pos(0, 0, z - (g.LS_T + t + 8) / 2) * Cylinder(13, g.LS_T - t - 8)
    return d, g.ebene_rueck(0).location * ls


def proben(st, cv):
    er = g.ebene_rueck(0)
    kreis = er * Pos(0, 0, -g.DOM_T / 2 + 2) * Cylinder(g.R_DOM + 1.5, g.DOM_T + 4)
    tief = er * Pos(0, 0, -50) * Cylinder(g.R_DOM + 1.5, 100)
    sitz = max((st & tief & (er * Pos(0, 0, -(g.DOM_T - .5) / 2) * Box(200, 200, g.DOM_T - .5))).solids(), key=lambda s: s.volume)
    deck = max((cv & (er * Pos(0, 0, -3) * Cylinder(g.R_DOM + 1.5, 30))).solids(), key=lambda s: s.volume)
    # Sensorecke: Ständer links oben um die Platine, unten parallel zur Rückseite abgeschnitten
    def tiefe(v, w):
        return -er.to_local_coords(g.ebene_front(w).from_local_coords((0, v, 0))).Z
    t0 = max(0.0, tiefe(76.0, 32.5))
    block = g.quader_front(-48, -35.6, 57.0, 80.0, -1, 60) & (er * Pos(0, 0, -t0 - 100) * Box(400, 400, 200))
    ecke = max((st & block).solids(), key=lambda s: s.volume)
    return sitz, deck, ecke, t0


def testmodell(sitz, ecke):
    """Lautsprecher- und Sensortasche als ein Teil (beide in Drucklage), verbunden durch eine 2 mm dicke Fußplatte."""
    def mitte(k, x=0.0):
        b = k.bounding_box()
        return Pos(x - b.center().X, -b.center().Y, -b.min.Z) * k
    r = sitz.bounding_box().size.X / 2
    a, l = (lambda b: (b.size.X, b.size.Y))(ecke.bounding_box())
    x = -(r + 6 + a / 2)
    s2, e2 = mitte(sitz), mitte(ecke, x)
    platte = Pos((x - a / 2 - 10) / 2 - 10, 0, 1) * Box(-(x - a / 2 - 10) - 20, l + 6, 2)
    platte = platte.fillet(4, platte.edges().filter_by(Axis.Z))
    platte = platte - Pos(0, 0, 1) * Cylinder(r - 1.0, 3) - Pos(x, 0, 1) * Box(a - 0.5, l - 0.5, 3)
    return g.nur_ein_koerper(s2 + e2 + platte, "Testmodell")


def druckplatte(name, teile, abstand=8.0):
    """Mehrere Teile in Drucklage nebeneinander, als getrennte, benannte Körper in einer Datei."""
    x, kinder = 0.0, []
    for n, k in teile:
        b = k.bounding_box()
        t = Compound(list((Pos(x - b.min.X, -b.center().Y, -b.min.Z) * k).solids()))
        t.label = n
        kinder.append(t)
        x += b.size.X + abstand
    return Compound(label=name, children=kinder)


def ueberhaenge(name, k, grenz=40.0, zeigen=8):
    """Nach unten zeigende Flächen flacher als grenz° zum Bett (k in Drucklage, Bett z = 0)."""
    liste = []
    for f in k.faces():
        pts, tri = f.tessellate(0.1)
        a_sum, xs, zs, w_min = 0.0, [], [], 90.0
        for a, b, c in tri:
            p, q, r = pts[a], pts[b], pts[c]
            n = (q - p).cross(r - p)
            if n.length < 1e-9:
                continue
            z = (p.Z + q.Z + r.Z) / 3
            winkel = math.degrees(math.acos(max(-1, min(1, -n.Z / n.length))))
            if winkel < grenz and z > 0.05:
                a_sum += n.length / 2
                w_min = min(w_min, winkel)
                xs += [p, q, r]
        if a_sum > 0.5:
            dx = max(p.X for p in xs) - min(p.X for p in xs); dy = max(p.Y for p in xs) - min(p.Y for p in xs)
            liste.append((a_sum, w_min, dx, dy, sum(p.X for p in xs) / len(xs), sum(p.Y for p in xs) / len(xs),
                          min(p.Z for p in xs)))
    liste.sort(reverse=True)
    print("\n%s: %d Flächen flacher als %.0f°, zusammen %.0f mm²" % (name, len(liste), grenz, sum(l[0] for l in liste)))
    for l in liste[:zeigen]:
        print("   %6.1f mm²  ab %2.0f°  %5.1f x %5.1f mm  bei x %6.1f y %6.1f z %5.1f" % l)


if __name__ == "__main__":
    st, grund = g.staender()
    cv, dt, ks = g.cover(grund), g.dichtung(), g.kabelstopfen()
    dsp, ls = attrappen()
    print("Ständer %.1f, Cover %.1f, Dichtung %.2f, Stopfen %.2f cm³"
          % tuple(x.volume / 1000 for x in (st, cv, dt, ks)))
    for n, a, b in (("Cover/Ständer", cv, st), ("Display/Ständer (Quetschrippen)", dsp, st), ("Lautsprecher/Ständer", ls, st),
                    ("Lautsprecher/Cover", ls, cv), ("Stopfen/Display", ks, dsp), ("Stopfen/Ständer", ks, st),
                    ("Stopfen/Lautsprecher", ks, ls), ("Dichtung/Ständer (Luft)", dt, st),
                    ("Dichtung/Cover (nur Berührung)", dt, cv), ("Dichtung/Lautsprecher (nur Rippe)", dt, ls)):
        print("  %-36s %8.2f mm³" % (n, summe(a & b)))
    for i, f in enumerate(g.fuesse(), 1):
        b = f.bounding_box()
        print("  Fuß %d: Ø %.1f x %.1f mm, z %.2f bis %.2f, im Ständer %.3f mm³, im Cover %.3f mm³"
              % (i, b.size.X, b.size.Z, b.min.Z, b.max.Z, summe(f & st), summe(f & cv)))
    uv, uw = g.RAND_U + g.PASS + g.USB_V, g.USB_W
    for r in (0.01, 1.0, 1.5, 2.0, 3.4):
        e = Plane(g.ebene_seite(g.GB / 2 + 0.01).origin + g.ebene_front(uw).from_local_coords((0, uv, 0)),
                  x_dir=g.ebene_front(0).y_dir, z_dir=(1, 0, 0))
        q = extrude(e * RectangleRounded(12, 7, r), amount=10)
        print("  USB-Stecker 12 x 7 mm, Eckradius %.1f / Ständer: %.3f mm³" % (r, summe(q & st)))
    sitz, deck, ecke, t0 = proben(st, cv)
    pe = g.druckebene("Staender")
    lage = {
        "Staender": pe.to_local_coords(st), "Cover": g.druckebene("Cover").to_local_coords(cv),
        "Dichtung_LS_TPU": g.druckebene("Dichtung").to_local_coords(dt),
        "Kabelstopfen_TPU": g.druckebene("Kabelstopfen").to_local_coords(ks),
        "Sensorriegel_TPU": g.druckebene("Sensorriegel").to_local_coords(g.sensorriegel()),
        "Fuss_TPU": g.druckebene("Fuss").to_local_coords(g.fuesse()[0]),
        "Probe_LS_Sitz": pe.to_local_coords(sitz), "Probe_LS_Cover": g.druckebene("Cover").to_local_coords(deck),
        "Probe_Sensor": Pos(0, 0, -t0) * pe.to_local_coords(ecke),
    }
    lage["Testmodell_Sensor_LS_PETG"] = testmodell(lage["Probe_LS_Sitz"], lage["Probe_Sensor"])
    if "--zeigen" in ARGS:
        from ocp_viewer import show, Camera
        show(lage["Testmodell_Sensor_LS_PETG"], names=["Testmodell"], colors=["#f2b630"], reset_camera=Camera.RESET,
             port=int(ARGS[ARGS.index("--port") + 1]) if "--port" in ARGS else 3939)
    alt = ZIEL / "alt_2026-12-13" / "Staender.step"
    alt = alt if alt.exists() else ZIEL / "Staender.step"
    ueberhaenge("Ständer alt (13.12.)", import_step(str(alt)))
    for n, k in lage.items():
        bb = k.bounding_box()
        k = Pos(-bb.center().X, -bb.center().Y, 0) * k
        bb = k.bounding_box()
        ueberhaenge(n, k)
        print("   %.1f x %.1f x %.1f mm, unten z = %.3f, %d Körper, gültig %s"
              % (bb.size.X, bb.size.Y, bb.size.Z, bb.min.Z, len(k.solids()), k.is_valid))
        if EXPORT and ("--proben" in ARGS or not n.startswith(("Probe_", "Testmodell"))):
            export_step(k, str(ZIEL / (n + ".step")))
    # Zwei Sammeldateien für den Druck: alles aus PETG, alles aus TPU
    for n, namen in (("Druck_PETG_Gehaeuse_und_Cover", ("Staender", "Cover")),
                     ("Druck_TPU_Teile", ("Dichtung_LS_TPU", "Kabelstopfen_TPU", "Sensorriegel_TPU") + 4 * ("Fuss_TPU",))):
        k = druckplatte(n, [(t, lage[t]) for t in namen])
        bb = k.bounding_box()
        print("\n%s: %.0f x %.0f x %.1f mm, %d Körper" % (n, bb.size.X, bb.size.Y, bb.size.Z, len(k.solids())))
        if EXPORT:
            export_step(k, str(ZIEL / (n + ".step")))
