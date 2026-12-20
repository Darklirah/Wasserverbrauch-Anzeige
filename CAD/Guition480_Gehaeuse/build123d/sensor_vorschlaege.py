"""Zwei Vorschläge für die SHT31-Befestigung an der linken Seite (19.12.2026), zum Ansehen im OCP-Viewer.

Platine 13 x 10 x 1,0 mm (Anschlüsse an einer Schmalseite), Sensor 2,5 x 2,5 x 1,8 mm, Lage auf der Platine
angenommen: Mitte. Front-Koordinaten: u = quer (links negativ), v = Front hinauf, w = Tiefe hinter der Glasfront.

A  "Sensortasche hinter der Platine": Platine liegt flach auf dem Boden des Freiraums hinter dem Display (oben links),
   links unter eine Nut in der Freiraumwand geschoben, rechts von einer Rastnase gehalten. Der Sensor zeigt nach hinten
   in eine kleine Tasche in der Wand; drei Bohrungen führen von dort durch die linke Seitenwand nach außen.
   Die Platine selbst trennt den Sensor vom warmen Raum hinter dem Display.
B  "Schlitz in der Seitenwand": Platine steht senkrecht in einem Schlitz der linken Display-Taschenwand und wird von vorn
   bis zum Anschlag eingeschoben; eine kleine Rastnase hält sie vorn, das eingepresste Display deckt sie ab.
   Der Sensor zeigt nach außen in ein Fenster in der Seitenwand.
"""
import sys
from build123d import Box, Cylinder, Pos, Rot, Axis, Plane, Vector

sys.argv = [sys.argv[0]]
import guition480 as g

PL_L, PL_B, PL_T = 13.0, 10.0, 1.0      # Platine: Länge (entlang v), Breite, Dicke
CH, CH_H = 2.5, 1.8                    # Sensor-Chip
V_MITTE = 66.5                         # Platinenmitte entlang der Front (oberhalb der Displaymitte 51,5)


def kasten(u0, u1, v0, v1, w0, w1):
    """Quader in Front-Koordinaten (w = Tiefe hinter der Glasfront)."""
    e = g.ebene_front(w0)
    return e * Pos((u0 + u1) / 2, (v0 + v1) / 2, -(w1 - w0) / 2) * Box(u1 - u0, v1 - v0, w1 - w0)


def bohrung_quer(u0, u1, v, w, d):
    e = g.ebene_front(w)
    return e * Pos((u0 + u1) / 2, v, 0) * Rot(0, 90, 0) * Cylinder(d / 2, u1 - u0)


def vorschlag_a(st):
    w_boden = g.W_R                       # Boden des Freiraums (18,6)
    u_wand = -(g.PB / 2 - g.AUFLAGE)      # Freiraumwand links (-40,95)
    v0, v1 = V_MITTE - PL_L / 2, V_MITTE + PL_L / 2
    u_pl0, u_pl1 = u_wand - 0.8, u_wand - 0.8 + PL_B        # 0,8 mm in der Nut
    # Nut links in der Freiraumwand
    st = st - kasten(u_wand - 1.0, u_wand + 0.1, v0 - 0.3, v1 + 0.3, w_boden - PL_T - 0.2, w_boden + 0.01)
    # Sensortasche hinter dem Chip
    uc = (u_pl0 + u_pl1) / 2
    st = st - kasten(uc - 2.0, uc + 2.0, V_MITTE - 2.0, V_MITTE + 2.0, w_boden - 0.01, w_boden + 2.0)
    # drei Lüftungsbohrungen von außen in die Tasche
    for dv in (-1.4, 0, 1.4):
        st = st - bohrung_quer(-g.HB - 1, uc, V_MITTE + dv, w_boden + 1.0, 1.2)
    # Rastnase rechts: Arm + Haken mit Einführschräge (vereinfacht als Quader)
    arm = kasten(u_pl1 + 0.2, u_pl1 + 1.4, V_MITTE - 2.5, V_MITTE + 2.5, w_boden - 2.4, w_boden + 0.01)
    haken = kasten(u_pl1 - 0.5, u_pl1 + 0.2, V_MITTE - 2.5, V_MITTE + 2.5, w_boden - 2.4, w_boden - PL_T - 0.05)
    st = st + arm + haken
    platine = kasten(u_pl0, u_pl1, v0, v1, w_boden - PL_T, w_boden)
    chip = kasten(uc - CH / 2, uc + CH / 2, V_MITTE - CH / 2, V_MITTE + CH / 2, w_boden, w_boden + CH_H)
    return st, platine, chip


def vorschlag_b(st):
    u_tasche = -g.PB / 2                  # Display-Taschenwand links (-43,65)
    w0, w1 = g.W_P + g.FREIRAUM - PL_B, g.W_P + g.FREIRAUM   # 8,6 .. 18,6
    v0, v1 = V_MITTE - PL_L / 2, V_MITTE + PL_L / 2
    # Schlitz: im Display-Bereich offen zur Tasche, im Freiraum-Bereich geschlossen
    st = st - kasten(u_tasche - PL_T - 0.15, u_tasche + 0.01, v0 - 0.2, v1 + 0.2, w0 - 0.5, w1)
    # Fenster für den Chip nach außen
    wc = (w0 + w1) / 2
    st = st - kasten(-g.HB - 1, u_tasche - PL_T, V_MITTE - 2.0, V_MITTE + 2.0, wc - 2.0, wc + 2.0)
    # Rastnase vorn im Schlitz (0,4 mm Wulst)
    st = st + kasten(u_tasche - PL_T - 0.15, u_tasche - PL_T + 0.25, v0 + 3, v1 - 3, w0 - 1.2, w0 - 0.5)
    platine = kasten(u_tasche - PL_T, u_tasche, v0, v1, w0, w1)
    chip = kasten(u_tasche - PL_T - CH_H, u_tasche - PL_T, V_MITTE - CH / 2, V_MITTE + CH / 2, wc - CH / 2, wc + CH / 2)
    return st, platine, chip


if __name__ == "__main__":
    st, grund = g.staender()
    sa, pa, ca = vorschlag_a(st)
    sb, pb, cb = vorschlag_b(st)
    versatz = Pos(-130, 0, 0)
    from ocp_viewer import show, Camera
    show(sa, pa, ca, versatz * sb, versatz * pb, versatz * cb,
         names=["A_Staender", "A_Platine", "A_Sensor", "B_Staender", "B_Platine", "B_Sensor"],
         colors=["#f2b630", "#2e8b57", "#222222", "#f2b630", "#2e8b57", "#222222"],
         alphas=[0.35, 1, 1, 0.35, 1, 1], reset_camera=Camera.RESET)
    print("A: Ständer %.1f cm³, B: Ständer %.1f cm³" % (sa.volume / 1000, sb.volume / 1000))
