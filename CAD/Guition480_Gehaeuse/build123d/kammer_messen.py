"""Luftvolumen der Kammer: Kammerprisma + Lautsprecherdurchgang bis zum Lautsprecher, minus Material."""
import sys, importlib
from build123d import extrude, Polygon, Plane, BuildSketch, Circle
def messen(bestand):
    sys.argv = ["x"] + (["--bestand"] if bestand else [])
    if "guition480" in sys.modules: del sys.modules["guition480"]
    import guition480 as g
    st, grund = g.staender()
    q = g.dreieck_innen(g.W_F - 0.01, g.WAND - 0.01, g.BODEN - 0.01)
    with BuildSketch(Plane.YZ) as s: Polygon(*q, align=None)
    raum = extrude(s.sketch, amount=g.HB - 0.01, both=True)
    luft = (raum & grund) - st
    # nur das zusammenhängende Stück, das den Lautsprecher berührt (größtes)
    teile = sorted(luft.solids(), key=lambda x: -x.volume)
    return teile[0].volume / 1000, g.KANAL_L
for b in (True, False):
    v, kl = messen(b)
    print(("Bestand" if b else "Neu    "), "Luft %.1f cm³, Kanal %.1f mm" % (v, kl))
