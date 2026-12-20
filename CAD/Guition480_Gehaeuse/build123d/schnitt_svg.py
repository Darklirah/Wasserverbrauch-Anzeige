"""Schnitt durch die Mittelebene (x = 0) als SVG, Ausschnitt um den Lautsprecher."""
import sys
from build123d import Plane, ExportSVG, LineType, Unit, Color, Box, Pos
import guition480 as g
st, grund = g.staender(); cv = g.cover(grund); dt = g.dichtung()
teile = [("St", st, (242, 182, 48)), ("Cv", cv, (91, 155, 213)), ("Dt", dt, (40, 40, 40))]
ex = ExportSVG(unit=Unit.MM, scale=4, margin=5)
ausschnitt = Pos(0, g.LS_Y, g.LS_Z) * Box(2, 70, 70)
for name, k, farbe in teile:
    sec = (k & ausschnitt) & Plane.YZ
    lay = name
    ex.add_layer(lay, fill_color=Color(*[c / 255 for c in farbe]), line_color=Color(0, 0, 0), line_weight=0.1)
    # Ansicht von rechts: Y nach rechts, Z nach oben
    ex.add_shape(Plane.YZ.to_local_coords(sec), layer=lay)
ex.write(sys.argv[1] if len(sys.argv) > 1 else "Ausgabe/schnitt_ls.svg")
print("ok")
