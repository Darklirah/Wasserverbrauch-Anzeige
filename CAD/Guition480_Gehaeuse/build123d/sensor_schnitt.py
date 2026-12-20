import sys
from build123d import Plane, ExportSVG, Unit, Color, Box, Pos, Vector
import sensor_vorschlaege as sv
g = sv.g
st, grund = g.staender()
v = Vector(0, g.sa, g.ca); n = Vector(0, -g.ca, g.sa)
for name, fn in (("A", sv.vorschlag_a), ("B", sv.vorschlag_b)):
    s, p, c = fn(st)
    # Schnittebene quer zur Front durch die Platinenmitte: x = quer, y = Tiefe (nach hinten = -n)
    ursprung = Vector(0, 0, 0) + v * sv.V_MITTE
    ebene = Plane(origin=ursprung, x_dir=(1, 0, 0), z_dir=v)
    fenster = ebene * Pos(-37, 12, 0) * Box(24, 30, 3)
    ex = ExportSVG(unit=Unit.MM, scale=8, margin=3)
    for lay, k, col in (("St", s, (0.95, 0.71, 0.19)), ("Pl", p, (0.18, 0.55, 0.34)), ("Ch", c, (0.1, 0.1, 0.1))):
        ex.add_layer(lay, fill_color=Color(*col), line_color=Color(0, 0, 0), line_weight=0.05)
        sec = (k & fenster) & ebene
        if sec.faces():
            ex.add_shape(ebene.to_local_coords(sec), layer=lay)
    ex.write(f"Ausgabe/sensor_{name}_schnitt.svg")
print("ok")
