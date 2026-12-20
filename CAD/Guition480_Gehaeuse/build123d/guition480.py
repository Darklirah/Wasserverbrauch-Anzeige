"""Guition-480-Ständer in build123d (Neubau 19.12.2026, abgeleitet aus param_erzeugen.py).

Koordinaten: X rechts (von vorn), Y nach hinten, Z oben, Tisch = Z 0.
Aufruf:  py guition480.py [--bestand] [--zeigen] [--export]
  --bestand  Stand 13.12.2026 nachbauen (zum Gegenprüfen mit den alten STEP)
  --zeigen   im OCP-Viewer anzeigen (Viewer vorher mit CAD-build123d/Viewer-starten.cmd starten)
  --export   STEP in Drucklage nach Ausgabe/ schreiben
"""
import math
import sys
from pathlib import Path

from build123d import (Axis, Box, BuildSketch, Circle, Cone, Cylinder, Face, Locations, Mode, Plane, Polygon,
                       Pos, Rectangle, RectangleRounded, Rot, SlotCenterToCenter, Solid, Vector,
                       export_step, extrude, revolve, fillet, mirror, Compound, Wire, make_face, Polyline)

BESTAND = "--bestand" in sys.argv

# ------------------------------------------------------------------ Parameter (Stand 13.12.2026)
P = dict(
    GB=86.5, GT=13.6, PASS=0.2, R_TASCHE=3.0, RIPPE_UEB=0.25, RIPPE_R=0.8, RIPPE_KONUS=2.0,
    AUFLAGE=2.5, FREIRAUM=5.0, USB_V=34.0, USB_W=7.0, USB_H=14.0, USB_D=9.0,
    DFG_U=29.0, DFG_V=49.0, DFG_B=8.0, DFG_H=5.0,
    LS_D=40.0, LS_T=20.0, LS_RAND_T=2.0, LS_KORB_D=36.0, LS_LUFT=0.25, BOHR_D=36.6,
    DICHT_T=1.5, DICHT_KOMP=1.2, LS_S=45.0, DOM_T=13.0, ANSCHL_L=25.0, ANSCHL_T=3.0, ANSCHL_RAND=1.0,
    COV_T=3.0, GITTER_T=2.0, GITTER_R=17.0, COV_LOCH=2.8, DRUCK_H=1.0, COV_BODENLUFT=0.5,
    NASE_B=8.0, NASE_WULST=0.5, DOM_NASE_T=1.6, DOM_NASE_L=8.0, SEIT_NASE_T=1.4, SEIT_NASE_L=7.0,
    SEIT_NASE_X=40.0, SEIT_NASE_S1=25.0, SEIT_NASE_S2=78.0,
    KANAL_B=13.0, KANAL_T=6.5, KANAL_WAND=1.6, FB_ZIEL=220.0, V_KAMMER=125.2,
    ALPHA=20.0, BETA=63.0, WAND=3.0, BODEN=3.0, OBEN_L=8.0, RAND_U=8.0, RAND_O=5.0, BREITE=93.0,
    FENSTER_T=8.0, FENSTER_RAND=6.0, FENSTER_RAND_H=9.5, FENSTER_R=4.0, FENSTER_SCHRAEGE=30.0,
    R_KINN=1.5, R_FRONT_OBEN=4.0, R_HINTEN_OBEN=2.5, R_HINTEN_UNTEN=2.0, R_SEITE=1.2, R_KANTE=0.5,
    FUSS_D=10.4,
)
if not BESTAND:
    P.update(
        USB_V=35.0, USB_W=7.8,   # 19.12.: Buchsenmitte vom Nutzer gemessen (über Geräteunterkante / hinter der Glasfront)
        V_KAMMER=123.7,      # 19.12.: neuer LS-Sitz nimmt 1,5 cm³ (kammer_messen.py, Differenz zum Bestand)
    )
# 19.12.: TPU-Dichtung mit Kragen um den Lautsprecherrand
KRAGEN_T = 0.0 if BESTAND else 1.0      # Platz für den Kragen in der Randtasche (0 = alter flacher Dichtring)
# 20.12.: Ring saß zu eng und war zu steif (Cover stand 0,5-1 mm über) -> Luft statt Pressung, nur Rippe und Lippe geben nach
KRAGEN_LUFT = 0.2                       # Luft je Seite: Kragen/Randtasche und Kragen/Lautsprecherrand
DICHT_FLACH = 0.5                       # flacher Teil unter dem Lautsprecher (gedruckt, passt; 0,8 war die Alternative)
RIPPE_H, RIPPE_B0, RIPPE_B1, RIPPE_RM = 0.5, 1.0, 0.4, 19.0   # Dichtrippe: Höhe, Breite unten/oben, mittlerer Radius
LIPPE_H, LIPPE_B = 0.6, 0.4             # Kragen läuft oben auf diese Breite zu
LS_FASE = 0.0 if BESTAND else 1.2       # 45°-Schräge am Boden der Randtasche: verkürzt den freien Absatz beim Druck
KERBE_B = 3.0                           # Kabelkerbe im flachen Ring (unten)
FREIRAUM_WAND = 0.0 if BESTAND else 2.0  # 20.12.: so viel Wand bleibt zwischen Freiraum und schräger Rückseite
# 20.12.: TPU-Füße zum Einkleben in die Fußmulden
FUSS_MULDE_T = 0.8                      # Tiefe der Mulden im Boden
FUSS_HOCH = 3.0                         # so weit stehen die Füße vor (mind. 3: Spalt für den Reflexkanal)
FUSS_SPIEL = 0.2                        # Luft je Seite in der Mulde
FUSS_FASE = 0.5                         # 45°-Fase an der Standfläche
MULDE_LINKS_VERSATZ = 0.0 if BESTAND else 10.8   # linke Mulde vorn kürzer, Platz für die Sensortasche
globals().update(P)

sa, ca = math.sin(math.radians(ALPHA)), math.cos(math.radians(ALPHA))
sb, cb = math.sin(math.radians(BETA)), math.cos(math.radians(BETA))
PB = GB + 2 * PASS
HU = PB / 2
LF = RAND_U + PB + RAND_O
W_P = GT
W_R = W_P + FREIRAUM
W_F = W_R + WAND
HOEHE = LF * ca
P1Y = LF * sa
P1BY = P1Y + OBEN_L
TIEFE = P1BY + HOEHE * cb / sb
COV_DY = COV_T / sb
SPITZE_Z = TIEFE / (sa / ca + cb / sb)
SPITZE_Y = SPITZE_Z * sa / ca
LS_Y = TIEFE - LS_S * cb
LS_Z = LS_S * sb
KAMMER_HB = BREITE / 2 - FENSTER_T - WAND
KANAL_U = -(KAMMER_HB - KANAL_B / 2)
R_P = LS_D / 2 + KRAGEN_T + LS_LUFT
P_T = DRUCK_H + LS_RAND_T + DICHT_KOMP
NR_DOM = R_P + 1.5
R_DOM = NR_DOM + DOM_NASE_T + 0.9 + 2.5
KANAL_L = KANAL_B * KANAL_T * (343000 / (2 * math.pi * FB_ZIEL)) ** 2 / (V_KAMMER * 1000) \
    - 1.46 * math.sqrt(KANAL_B * KANAL_T / math.pi)
KANAL_V0 = (W_F + KANAL_T + KANAL_WAND) * sa / ca + 1.0
KANAL_VHI = (W_F + KANAL_T / 2) * sa / ca + KANAL_L
USB_VG = RAND_U + PASS + USB_V
HB = BREITE / 2


# ------------------------------------------------------------------ SHT31-Sensor und Kabelstopfen: Maße
# Sensor von vorn eingeschoben (vor dem Display), Anschlüsse nach vorn, Chip nach außen/oben. Front-Koordinaten:
# u quer (links negativ), v Front hinauf, w Tiefe hinter der Glasfront. Platinenmodell: 3D-Modelle Sensoren/SHT3xx.py
PL_L, PL_B, PL_T = 13.0, 10.5, 1.52
CHIP, CHIP_H, HINTEN_H = 2.5, 0.9, 1.08           # 0,9 + 1,52 + 1,08 = 3,5
W0 = 17.0                                         # Anschlusskante (Display-Rückseite 13,6)
V1 = 73.5; V0 = V1 - PL_B                         # Ober-/Unterkante
UA = -42.3; UI = UA + PL_T                        # Außen-/Innenfläche der Leiterplatte
W1 = W0 + PL_L
CW0 = W1 - 3.4 - CHIP; CV0 = V1 - 2.0 - CHIP      # Chip
SP = 0.2                                          # Spiel je Seite (PETG; war 0,15)
RAND = 0.6                                        # so tief fasst die Nut die Platine
AUS = 1.2                                         # Wandstärke über dem Chip
# TPU-Riegel vor der Platine (ersetzt den Federarm, der im Probedruck 19.12. abbrach)
RG_W0, RG_W1 = 13.75, 15.4                        # Querstück: 0,15 hinter dem Display bis Beginn der Zähne
RG_DRUCK = 0.15                                   # Zähne drücken so weit auf die Platinenkante
RG_PRESS = 0.0                                    # Übermaß des Querstücks oben und unten (20.12.: war 0,15, zu eng)
RG_KEIL = 0.4                                     # so viel schmaler oben und unten an der Platinenseite
RG_WULST = 0.25                                   # Überstand der Rastwulst am Riegel (Kerbe im Ständer: RG_NT)
RG_ZAHN = 1.0                                     # Zahnbreite; die Zähne stehen zwischen den 4 Adern (Raster 2,54)
RG_NW, RG_NR, RG_NT = 14.6, 0.6, 0.3              # Rastwulst: Lage w, Radius, Höhe
VO = 13.0                                         # Beginn der Schnitte (offen zum Display)
DFG_VM = RAND_U + PASS + DFG_V                    # Mitte der Kabeldurchführung
# 20.12.: Stopfen war zu groß/zu hart -> Keil statt 0,15 mm Übermaß, flachere Lippe
STOPF_UEB = 0.0                                   # Übermaß je Seite am Flansch (0 = genau so groß wie die Öffnung)
STOPF_KEIL = 0.4                                  # so viel schmaler je Seite am Ende zur Kammer
STOPF_LIPPE = 0.3                                 # Rastlippe steht je Seite so weit über die Öffnung (war 0,6)
KABEL = (1.0, 2.0)                                # Lautsprecherkabel ca. 1 x 2 mm (Maß Nutzer)


# ------------------------------------------------------------------ Bezugsebenen
def ebene_front(t=0.0):
    """x = quer, y = Front hinauf, Normale aus der Front heraus; t = Tiefe hinter der Front."""
    return Plane(origin=(0, t * ca, -t * sa), x_dir=(1, 0, 0), z_dir=(0, -ca, sa))


def ebene_rueck(t=0.0):
    """x = quer, y = Schenkel hinab, Normale nach hinten oben; Ursprung = Lautsprechermitte."""
    return Plane(origin=(0, LS_Y - t * sb, LS_Z - t * cb), x_dir=(1, 0, 0), z_dir=(0, sb, cb))


def ebene_seite(x):
    """x_lokal = global Y, y_lokal = global Z, Normale +X."""
    return Plane(origin=(x, 0, 0), x_dir=(0, 1, 0), z_dir=(1, 0, 0))


def skizze(ebene, bauer):
    with BuildSketch(ebene) as s:
        bauer()
    return s.sketch


def nur_ein_koerper(s, name):
    sol = s.solids()
    assert len(sol) == 1, f"{name}: {len(sol)} Körper"
    assert s.is_valid, f"{name}: ungültig"
    return sol[0]


# ------------------------------------------------------------------ Grundform
def grundform():
    prof = skizze(Plane.YZ, lambda: Polygon((0, 0), (P1Y, HOEHE), (P1BY + COV_DY, HOEHE), (TIEFE + COV_DY, 0),
                                            align=None))
    g = extrude(prof, amount=HB, both=True)
    for (y, z), r in (((0, 0), R_KINN), ((P1Y, HOEHE), R_FRONT_OBEN),
                      ((P1BY + COV_DY, HOEHE), R_HINTEN_OBEN), ((TIEFE + COV_DY, 0), R_HINTEN_UNTEN)):
        k = [e for e in g.edges() if e.length > 1 and all(abs(v.Y - y) < 1e-3 and abs(v.Z - z) < 1e-3
                                                          for v in e.vertices())]
        g = g.fillet(r, k)
    k = [e for e in g.edges() if e.bounding_box().size.X < 1e-6 and abs(abs(e.bounding_box().min.X) - HB) < 1e-6]
    return g.fillet(R_SEITE, k)


def halbraum(ebene, hinter=True):
    """Großer Block auf der Innenseite (hinter=True) bzw. Außenseite einer Ebene."""
    b = Box(400, 400, 400)
    return ebene * Pos(0, 0, -200 if hinter else 200) * b


# ------------------------------------------------------------------ Kammer (Dreieck versetzt)
def dreieck_innen(o_front, o_hinten, o_unten):
    yf0 = o_front / ca
    yr0 = TIEFE - o_hinten / sb
    q0 = (yf0 + o_unten * sa / ca, o_unten)
    q2 = (yr0 - o_unten * cb / sb, o_unten)
    zs = (yr0 - yf0) / (sa / ca + cb / sb)
    q1 = (yf0 + zs * sa / ca, zs)
    return q0, q1, q2


def staender():
    g = grundform()
    st = g - halbraum(ebene_rueck(0), hinter=False)
    grund = g
    # Kammer
    q = dreieck_innen(W_F, WAND, BODEN)
    kam = extrude(skizze(Plane.YZ, lambda: Polygon(*q, align=None)), amount=KAMMER_HB, both=True)
    st = st - kam
    # Dom
    dom = extrude(skizze(ebene_rueck(0), lambda: Circle(R_DOM)), amount=DOM_T, dir=-ebene_rueck().z_dir)
    st = st + (dom & grund)
    # Reflexkanal-Wand
    e = ebene_front(W_F - 0.5)
    with BuildSketch(e) as s:
        with Locations((KANAL_U, (KANAL_V0 + KANAL_VHI) / 2)):
            Rectangle(KANAL_B + 2 * KANAL_WAND, KANAL_VHI - KANAL_V0)
    kw = extrude(s.sketch, amount=KANAL_T + KANAL_WAND + 0.5, dir=-e.z_dir)
    st = st + kw
    # Display-Tasche, Einführung, Freiraum
    e0 = ebene_front(0)
    with BuildSketch(e0) as s:
        with Locations((0, RAND_U + PB / 2)):
            RectangleRounded(PB, PB, R_TASCHE)
    st = st - extrude(s.sketch, amount=W_P, dir=-e0.z_dir)
    with BuildSketch(e0) as s:
        with Locations((0, RAND_U + PB / 2)):
            RectangleRounded(PB + 1.6, PB + 1.6, R_TASCHE + 0.8)
    st = st - extrude(s.sketch, amount=0.8, dir=-e0.z_dir, taper=45)
    e = ebene_front(W_P)
    with BuildSketch(e) as s:
        with Locations((0, RAND_U + PB / 2)):
            RectangleRounded(PB - 2 * AUFLAGE, PB - 2 * AUFLAGE, 3.0)
    frei = extrude(s.sketch, amount=FREIRAUM, dir=-e.z_dir)
    if FREIRAUM_WAND:          # obere hintere Ecke parallel zur Rückseite abschrägen, sonst stößt sie durch
        frei = frei & halbraum(ebene_rueck(FREIRAUM_WAND))
    st = st - frei
    # Quetschrippen
    e = ebene_front(1.0)
    ab = RIPPE_R - PASS - RIPPE_UEB
    r0 = RIPPE_R - (W_P - 1.0) * math.tan(math.radians(RIPPE_KONUS))
    pos = [(s * (HU + ab), RAND_U + PASS + dv) for dv in (20, 66) for s in (1, -1)]
    pos += [(du, RAND_U - ab) for du in (-25, 25)] + [(du, RAND_U + PB + ab) for du in (-25, 25)]
    with BuildSketch(e) as s:
        with Locations(*pos):
            Circle(r0)
    st = st + extrude(s.sketch, amount=W_P - 1.0, dir=-e.z_dir, taper=-RIPPE_KONUS)
    # USB-Langloch rechts
    usb_y = USB_VG * sa + USB_W * ca
    usb_z = USB_VG * ca - USB_W * sa
    e = ebene_seite(HB)
    dl = USB_H / 2 - USB_D / 2
    with BuildSketch(e) as s:
        with Locations((usb_y, usb_z)):
            SlotCenterToCenter(2 * dl, USB_D, rotation=90 - ALPHA)
    st = st - extrude(s.sketch, amount=HB - HU + 1, dir=-e.z_dir)
    # Kabeldurchführung
    e = ebene_front(W_R)
    with BuildSketch(e) as s:
        with Locations((DFG_U, RAND_U + PASS + DFG_V)):
            Rectangle(DFG_B, DFG_H)
    st = st - extrude(s.sketch, amount=WAND + 0.5, dir=-e.z_dir)
    # Reflexkanal
    e = ebene_front(W_F)
    with BuildSketch(e) as s:
        with Locations((KANAL_U, (-20 + KANAL_VHI) / 2)):
            Rectangle(KANAL_B, KANAL_VHI + 20)
    st = st - extrude(s.sketch, amount=KANAL_T, dir=-e.z_dir)
    st = nur_ein_koerper(st, "Staender Stufe 2")
    st = staender_stufe3(st)
    st = sichtkanten(st)
    if not BESTAND:
        st = sensortasche(st)
    return nur_ein_koerper(st, "Staender"), grund


LS_ACHSE = Axis(origin=(0, LS_Y, LS_Z), direction=(0, sb, cb))
Y_R = Vector(0, cb, -sb)          # Rückseite: Schenkel hinab
N_R = Vector(0, sb, cb)           # Rückseite: Normale nach außen
LS_MITTE = Vector(0, LS_Y, LS_Z)
DOM_DREH = 0 if BESTAND else 180  # 19.12.: Rastnasen 180° gedreht, Ausbuchtung unten zwischen zwei Nasen


def tasche_rueck(t, laenge, bauer, raus=False):
    e = ebene_rueck(t)
    with BuildSketch(e) as s:
        bauer()
    return extrude(s.sketch, amount=laenge, dir=e.z_dir if raus else -e.z_dir)


def gerundetes_dreieck(ebene, punkte, r):
    from build123d import fillet as fil2
    with BuildSketch(ebene) as s:
        Polygon(*punkte, align=None)
        fil2(s.vertices(), r)
    return s.sketch


def staender_stufe3(st):
    # Seitenmulden, Wände geschrägt, rechts gebaut und gespiegelt
    q = dreieck_innen(W_F, FENSTER_RAND_H, FENSTER_RAND)
    sk = gerundetes_dreieck(ebene_seite(HB), q, FENSTER_R)
    fen = extrude(sk, amount=FENSTER_T, dir=(-1, 0, 0), taper=FENSTER_SCHRAEGE)
    # Muldenrand: 45°-Fase R_KANTE statt Verrundung (OCC kann die Randkette nicht verrunden)
    from build123d import offset as off2
    lippe = extrude(off2(sk, R_KANTE), amount=R_KANTE, dir=(-1, 0, 0), taper=45)
    fen = fen + lippe
    links = mirror(fen, Plane.YZ)
    if MULDE_LINKS_VERSATZ:     # linke Mulde vorn kürzer -> Platz für die Sensortasche
        ql = dreieck_innen(W_F + MULDE_LINKS_VERSATZ, FENSTER_RAND_H, FENSTER_RAND)
        skl = gerundetes_dreieck(ebene_seite(HB), ql, FENSTER_R)
        links = mirror(extrude(skl, amount=FENSTER_T, dir=(-1, 0, 0), taper=FENSTER_SCHRAEGE)
                       + extrude(off2(skl, R_KANTE), amount=R_KANTE, dir=(-1, 0, 0), taper=45), Plane.YZ)
    st = st - fen - links
    # Lautsprechersitz
    st = st - tasche_rueck(0, P_T, lambda: Circle(R_P))
    st = st - tasche_rueck(P_T, DOM_T - P_T + 1, lambda: Circle(BOHR_D / 2))
    st = anschluesse(st)
    st = st + kanal_stuetze()
    # Rastschlitze am Dom (3 im Kreis)
    def schlitz(yb):
        with Locations((0, (NR_DOM - 0.7 + yb) / 2)):
            Rectangle(NASE_B + 0.8, yb - (NR_DOM - 0.7))
    s1 = tasche_rueck(0, DOM_NASE_L + 0.6, lambda: schlitz(NR_DOM + DOM_NASE_T + 0.1))
    s2 = tasche_rueck(DOM_NASE_L - 1.5, 2.1, lambda: schlitz(NR_DOM + DOM_NASE_T + 0.9))
    for w in (0, 120, 240):
        st = st - (s1 + s2).rotate(LS_ACHSE, w + DOM_DREH)
    # Rastschlitze seitlich
    def seit(x_innen, x_aussen, hb):
        orte = []
        for yl in (LS_S - SEIT_NASE_S1, LS_S - SEIT_NASE_S2):
            for sg in (1, -1):
                orte.append((sg * (x_innen + x_aussen) / 2, yl))
        with Locations(*orte):
            Rectangle(x_aussen - x_innen, 2 * hb)
    st = st - tasche_rueck(0, SEIT_NASE_L + 0.6,
                           lambda: seit(SEIT_NASE_X - 0.7, SEIT_NASE_X + SEIT_NASE_T + 0.1, NASE_B / 2 + 0.4))
    st = st - tasche_rueck(SEIT_NASE_L - 1.5, 2.1,
                           lambda: seit(SEIT_NASE_X - 0.7, SEIT_NASE_X + SEIT_NASE_T + 0.9, NASE_B / 2 + 0.4))
    # Griffkerbe, Fußmulden
    def kerbe():
        with Locations((0, LS_S + 1)):
            Rectangle(14, 18)
    st = st - tasche_rueck(0, 1.5, kerbe)
    with BuildSketch(Plane.XY) as s:
        with Locations(*fuss_orte()):
            Circle(FUSS_D / 2)
    st = st - extrude(s.sketch, amount=FUSS_MULDE_T)
    return nur_ein_koerper(st, "Staender Stufe 3")


def anschluesse(st):
    """Ausbuchtung für die Lötanschlüsse im Durchgang. Bestand: oben (lokal -y) mit 1-mm-Steg."""
    hoch = BOHR_D / 2 + ANSCHL_T if BESTAND else R_P       # neu: endet bündig an der Randtasche
    vz = -1 if BESTAND else 1
    def bucht():
        with Locations((0, vz * hoch / 2)):
            RectangleRounded(ANSCHL_L, hoch, 1.0)
    if LS_FASE:
        er = ebene_rueck(0)
        ring = er * Pos(0, 0, -P_T + LS_FASE / 2) * (Cylinder(R_P + 0.3, LS_FASE) - Cone(R_P - LS_FASE, R_P, LS_FASE))
        st = st + (ring - tasche_rueck(P_T - LS_FASE, LS_FASE, bucht))
    st = st - tasche_rueck(P_T, DOM_T - P_T + 1, bucht)
    if BESTAND:
        def ring():
            Circle(R_P + 0.5)
            Circle(R_P - ANSCHL_RAND, mode=Mode.SUBTRACT)
        st = st + tasche_rueck(P_T, ANSCHL_RAND, ring)
    return st


def kanal_stuetze():
    w = W_F + KANAL_T + KANAL_WAND

    def punkt(v, n):
        return (v * sa + w * ca + n * sb, v * ca - w * sa + n * cb)

    def laenge(v):
        y, z = punkt(v, 0)
        return ((TIEFE - y) * sb - z * cb) - DOM_T + 1

    v0, v1 = KANAL_VHI, KANAL_VHI - 8
    pts = [punkt(v0, 0), punkt(v1, 0), punkt(v1, laenge(v1)), punkt(v0, laenge(v0))]
    e = ebene_seite(KANAL_U + KANAL_B / 2)
    with BuildSketch(e) as s:
        Polygon(*pts, align=None)
    return extrude(s.sketch, amount=KANAL_WAND)


def sichtkanten(st):
    """R_KANTE an den scharfen Kanten der Seitenflächen (Muldenrand, USB-Loch), nicht an der Trennebene."""
    kand = []
    for f in st.faces():
        if f.geom_type.name != "PLANE":
            continue
        n = f.normal_at()
        if abs(abs(n.X) - 1) > 1e-6 or abs(abs(f.center().X) - HB) > 1e-3:
            continue
        for e in f.edges():
            p = e.center()
            if abs((p - LS_MITTE).dot(N_R)) < 1e-3:
                continue
            kand.append((e, f))
    # Nachbarflächen: alle Flächen, die die Kante enthalten
    alle = [(g, g.edges()) for g in st.faces()]
    scharf = []
    for e, f in kand:
        for g, ge in alle:
            if g.is_same(f) or not any(e.is_same(k) for k in ge):
                continue
            try:
                ng = g.normal_at(e.center())
            except Exception:
                continue
            if abs(ng.dot(f.normal_at())) < 0.99:
                scharf.append(e)
                break
    # Muldenrand (hat schon die Fase) ausnehmen: alles innerhalb des um 1 mm erweiterten Muldendreiecks
    q = dreieck_innen(W_F - 1, FENSTER_RAND_H - 1, FENSTER_RAND - 1)

    def im_dreieck(y, z):
        d = [(q[(i + 1) % 3][0] - q[i][0]) * (z - q[i][1]) - (q[(i + 1) % 3][1] - q[i][1]) * (y - q[i][0])
             for i in range(3)]
        return all(v >= 0 for v in d) or all(v <= 0 for v in d)
    scharf = [e for e in scharf if not im_dreieck(e.center().Y, e.center().Z)]
    print("Sichtkanten:", len(scharf))
    # alle zusammen; Kanten, die OCC als Fehler meldet, mit kleinerem Radius nachholen
    import re as _re
    gruppe, rest = list(scharf), []
    for _ in range(6):
        try:
            st = st.fillet(R_KANTE, gruppe)
            break
        except Exception as ex:
            orte = [Vector(*map(float, m)) for m in _re.findall(r"at \(([-\d.e]+), ([-\d.e]+), ([-\d.e]+)\)", str(ex))]
            weg = [e for e in gruppe if min(e.distance_to(o) for o in orte) <= 1e-2] if orte else []
            if not weg:
                print("  Verrundung nicht möglich"); return st
            rest += [e.center() for e in weg]
            gruppe = [e for e in gruppe if e not in weg]
    print("  R %.1f: %d Kanten" % (R_KANTE, len(gruppe)))
    for r in (0.3, 0.2):
        if not rest:
            break
        kanten = [k for k in st.edges() if any((k.center() - m).length < 1e-3 for m in rest)]
        try:
            st = st.fillet(r, kanten)
            print("  R %.1f: %d Kanten" % (r, len(kanten)))
            rest = []
        except Exception:
            continue
    if rest:
        print("  ohne Rundung: %d Kanten" % len(rest))
    return st


# ------------------------------------------------------------------ Cover
def cover(grund):
    cv = grund & halbraum(ebene_rueck(0), hinter=False)
    cv = cv - Pos(0, 0, -200 + COV_BODENLUFT) * Box(400, 400, 400)
    z0 = COV_BODENLUFT
    k = [e for e in cv.edges() if abs(e.bounding_box().min.Z - z0) < 1e-4 and abs(e.bounding_box().max.Z - z0) < 1e-4]
    cv = cv.fillet(R_KANTE, k)
    cv = cv - tasche_rueck(0, COV_T - GITTER_T, lambda: Circle(GITTER_R + 0.8), raus=True)
    teil, gr = 3.8, GITTER_R
    orte = []
    for j in range(-6, 7):
        for i in range(-7, 8):
            x = i * teil + (teil / 2 if j % 2 else 0)
            y = j * teil * math.sqrt(3) / 2
            if math.hypot(x, y) <= gr - COV_LOCH / 2:
                orte.append((x, y))
    print("Gitterlöcher:", len(orte))
    def loecher():
        with Locations(*orte):
            Circle(COV_LOCH / 2)
    cv = cv - tasche_rueck(0, 20, loecher, raus=True)
    cv = cv + druckring()
    # Rastnasen am Dom
    def nase():
        with Locations((0, NR_DOM + DOM_NASE_T / 2)):
            Rectangle(NASE_B, DOM_NASE_T)
    n1 = tasche_rueck(0, DOM_NASE_L, nase)
    e = Plane(origin=LS_MITTE, x_dir=Y_R, z_dir=(1, 0, 0))   # lokal x = Schenkel hinab, y = Normale
    n2 = extrude(wulst_skizze(e, NR_DOM + DOM_NASE_T, DOM_NASE_L, 1), amount=NASE_B / 2, both=True)
    for w in (0, 120, 240):
        cv = cv + (n1 + n2).rotate(LS_ACHSE, w + DOM_DREH)
    # Rastnasen seitlich
    def seitnase():
        orte = [(sg * (SEIT_NASE_X + SEIT_NASE_T / 2), yl) for yl in (LS_S - SEIT_NASE_S1, LS_S - SEIT_NASE_S2)
                for sg in (1, -1)]
        with Locations(*orte):
            Rectangle(SEIT_NASE_T, NASE_B)
    cv = cv + tasche_rueck(0, SEIT_NASE_L, seitnase)
    for yl in (LS_S - SEIT_NASE_S1, LS_S - SEIT_NASE_S2):
        e = Plane(origin=LS_MITTE + Y_R * yl, x_dir=(1, 0, 0), z_dir=-Y_R)   # lokal x = quer, y = Normale
        for sg in (1, -1):
            cv = cv + extrude(wulst_skizze(e, SEIT_NASE_X + SEIT_NASE_T, SEIT_NASE_L, sg), amount=NASE_B / 2, both=True)
    return nur_ein_koerper(cv, "Cover")


def druckring():
    def ring():
        Circle(LS_D / 2 - 0.2 if BESTAND else R_P - 0.2)   # neu: drückt Rand + Kragen
        Circle(LS_KORB_D / 2 + 0.3, mode=Mode.SUBTRACT)
    return tasche_rueck(0, DRUCK_H, ring)


def wulst_skizze(e, x_basis, laenge, vz):
    pts = [(vz * (x_basis - 0.01), -laenge), (vz * (x_basis + NASE_WULST), -laenge + 0.8),
           (vz * (x_basis + NASE_WULST), -laenge + 1.5), (vz * (x_basis - 0.01), -laenge + 1.5)]
    with BuildSketch(e) as s:
        Polygon(*pts, align=None)
    return s.sketch


def dichtung():
    """TPU-Dichtung in Gebrauchslage. Bestand: flacher Ring. Neu: flacher Ring mit Dichtrippe + Kragen um den LS-Rand,
    Kabelkerbe unten im flachen Ring. Kragenhöhe = Platz in der Tasche, wird also nicht gequetscht."""
    if BESTAND:
        return dichtring_bestand()
    flach = DICHT_FLACH
    ri, ra = LS_KORB_D / 2 + 0.3, R_P - KRAGEN_LUFT
    ki = LS_D / 2 + KRAGEN_LUFT
    h = P_T - DRUCK_H                                                   # Taschenboden bis Druckring des Covers
    km = (ki + ra) / 2
    profil = [(ri, 0), (ra - LS_FASE, 0), (ra, LS_FASE), (ra, h - LIPPE_H), (km + LIPPE_B / 2, h), (km - LIPPE_B / 2, h),
              (ki, h - LIPPE_H), (ki, flach), (RIPPE_RM + RIPPE_B0 / 2, flach), (RIPPE_RM + RIPPE_B1 / 2, flach + RIPPE_H),
              (RIPPE_RM - RIPPE_B1 / 2, flach + RIPPE_H), (RIPPE_RM - RIPPE_B0 / 2, flach), (ri, flach)]
    ring = revolve(Plane.XZ * make_face(Polyline(*profil, close=True)), Axis.Z)
    hk = flach + RIPPE_H
    kerbe = Pos(0, ki / 2, hk / 2) * Box(KERBE_B, ki, hk + 0.02) & Cylinder(ki, 10)   # Kragen bleibt ganz
    return nur_ein_koerper(ebene_rueck(P_T) * (ring - kerbe), "Dichtung")


def dichtring_bestand():
    e = ebene_rueck(P_T)
    with BuildSketch(e) as s:
        Circle(R_P - 0.2)
        Circle(LS_KORB_D / 2 + 0.3, mode=Mode.SUBTRACT)
    return extrude(s.sketch, amount=DICHT_T, dir=e.z_dir)


# ------------------------------------------------------------------ SHT31-Sensor und Kabelstopfen
def quader_front(u0, u1, v0, v1, w0, w1):
    return ebene_front(w0) * Pos((u0 + u1) / 2, (v0 + v1) / 2, -(w1 - w0) / 2) * Box(u1 - u0, v1 - v0, w1 - w0)


def sensortasche(st):
    # Nut für die Leiterplatte
    st = st - quader_front(UA - SP, UI + SP, V0 - SP, V1 + SP, VO, W1 + SP)
    # Freiraum für Chip/Lötstellen außen und Bauteile innen (Platine nur am Rand geführt)
    st = st - quader_front(UA - 1.3, UI + 1.4, V0 + RAND, V1 - RAND, VO, W1 + SP)
    # vorn bis zum Rand offen: dort liegen die Lötpunkte dicht an der Kante
    st = st - quader_front(UA - 1.3, UI + 1.4, V0 - SP, V1 + SP, VO, 19.4)
    # Sensorkammer vor dem Chip, außen bleibt AUS stehen
    cw, cv = CW0 + CHIP / 2, 70.0
    st = st - quader_front(-HB + AUS, UA, cv - 3.4, cv + 2.9, cw - 4.2, cw + 4.2)
    for i in range(4):
        w = cw + (i - 1.5) * 2.2
        st = st - quader_front(-HB - 1, -HB + AUS + 0.1, cv - 3.0, cv + 2.6, w - 0.6, w + 0.6)
    # Rastkerben für den TPU-Riegel oben und unten
    for v, sg in ((V0 - SP, 1), (V1 + SP, -1)):
        st = st - rastwulst(v + sg * (RG_NR - RG_NT), UA - 1.3, UI + 1.4, RG_NR)
    return st


def rastwulst(v, u0, u1, r):
    """Zylinder quer (Achse u) bei w = RG_NW."""
    o = ebene_front(RG_NW).from_local_coords((u0, v, 0))
    return extrude(Plane(origin=o, x_dir=ebene_front(0).y_dir, z_dir=(1, 0, 0)) * Circle(r), amount=u1 - u0)


def sensorriegel():
    """TPU-Riegel: Querstück klemmt und rastet vor der Platine, drei Zähne drücken auf die Platinenkante.
    Die Adern laufen zwischen den Zähnen nach innen in den Freiraum. Das Display sichert ihn von vorn."""
    u0, u1 = UA - 1.1, UI + 1.2
    va, vb = V0 - SP - RG_PRESS, V1 + SP + RG_PRESS
    e = Plane(origin=ebene_front(0).from_local_coords((u0, 0, 0)), x_dir=ebene_front(0).y_dir, z_dir=(1, 0, 0))   # x = v, y = -w
    t = extrude(e * make_face(Polyline((va, -RG_W0), (vb, -RG_W0), (vb - RG_KEIL, -RG_W1), (va + RG_KEIL, -RG_W1), close=True)),
                amount=u1 - u0)
    for i in (-1, 0, 1):
        m = (V0 + V1) / 2 + i * 2.54
        t = t + quader_front(u0, u1, m - RG_ZAHN / 2, m + RG_ZAHN / 2, RG_W1 - 0.1, W0 + RG_DRUCK)
    for v, sg in ((va, 1), (vb, -1)):
        t = t + rastwulst(v + sg * (RG_NR - RG_WULST), u0, u1, RG_NR)
    return nur_ein_koerper(t, "Sensorriegel")


def kabelstopfen():
    """TPU-Stopfen für die Kabeldurchführung: keilförmiger Block, Flansch zum Display, Lippe zur Kammer,
    Kabelloch 0,2 mm enger als das Kabel, seitlich geschlitzt (Kabel samt Stecker zuerst durchs Loch, dann Stopfen aufs Kabel)."""
    from build123d import RectangleRounded, Rectangle
    f = lambda w: ebene_front(w) * Pos(DFG_U, DFG_VM, 0)
    e = lambda w: Plane(f(w))
    def block(w0, w1, b, h, r=0.8, taper=0):
        return extrude(e(w0) * RectangleRounded(b, h, r), amount=w1 - w0, dir=tuple(-ebene_front(0).z_dir), taper=taper)
    b, h = DFG_B + 2 * STOPF_UEB, DFG_H + 2 * STOPF_UEB
    lb, lh = DFG_B + 2 * STOPF_LIPPE, DFG_H + 2 * STOPF_LIPPE
    keil = math.degrees(math.atan(STOPF_KEIL / (WAND + 0.2)))
    t = block(W_R - 1.2, W_R, DFG_B + 3.3, DFG_H + 3.3, 1.5)                        # Flansch 1,2 mm im Freiraum
    t += block(W_R, W_F + 0.2, b, h, taper=keil)                        # Block in der Wand, zur Kammer schmaler
    t += block(W_F + 0.2, W_F + 1.4, lb, lh, 0.9, taper=30)   # Rastlippe, läuft spitz zu
    loch = block(W_R - 2, W_F + 2, KABEL[1] - 0.2, KABEL[0] - 0.2, 0.35)
    schlitz = quader_front(DFG_U, DFG_U + 8, DFG_VM - 0.15, DFG_VM + 0.15, W_R - 2, W_F + 2)
    return nur_ein_koerper(t - loch - schlitz, "Kabelstopfen")


# ------------------------------------------------------------------ TPU-Füße
def fuss_orte():
    return [(-36, 9), (36, 9), (-36, TIEFE - 9), (36, TIEFE - 9)]


def fuesse():
    """Vier gleiche Scheiben in Gebrauchslage: Klebefläche am Muldenboden, Standfläche bei z = -FUSS_HOCH."""
    h = FUSS_MULDE_T + FUSS_HOCH
    f = Pos(0, 0, FUSS_MULDE_T - h / 2) * Cylinder(FUSS_D / 2 - FUSS_SPIEL, h)
    f = f.chamfer(FUSS_FASE, None, [k for k in f.edges() if abs(k.center().Z + FUSS_HOCH) < 1e-6])
    return [Pos(x, y, 0) * f for x, y in fuss_orte()]


# ------------------------------------------------------------------ Drucklage
def druckebene(teil):
    """Ebene, die beim Drucken auf dem Bett liegt (Normale = nach oben)."""
    n = ebene_front(0).z_dir
    return {
        "Fuss": Plane(origin=(*fuss_orte()[0], FUSS_MULDE_T), x_dir=(1, 0, 0), z_dir=(0, 0, -1)),   # Klebefläche aufs Bett
        "Staender": Plane(origin=LS_MITTE, x_dir=(1, 0, 0), z_dir=-N_R),                     # Rückseite aufs Bett
        "Cover": Plane(origin=LS_MITTE + N_R * COV_T, x_dir=(1, 0, 0), z_dir=-N_R),          # Sichtseite aufs Bett
        "Dichtung": Plane(origin=ebene_rueck(P_T).origin, x_dir=(1, 0, 0), z_dir=N_R),       # flacher Ring aufs Bett
        "Sensorriegel": Plane(origin=ebene_front(RG_W0).from_local_coords((UA, (V0 + V1) / 2, 0)),
                              x_dir=(1, 0, 0), z_dir=-n),                                    # Querstück aufs Bett
        "Kabelstopfen": Plane(origin=ebene_front(W_R - 1.2).from_local_coords((DFG_U, DFG_VM, 0)),
                              x_dir=(1, 0, 0), z_dir=-n),                                    # Flansch aufs Bett
    }[teil]


if __name__ == "__main__":
    st, grund = staender()
    cv = cover(grund)
    print("Ständer: %.1f cm³   Cover: %.1f cm³" % (st.volume / 1000, cv.volume / 1000))
    dt = dichtung()
    print("Dichtung: %.2f cm³" % (dt.volume / 1000))
    print("Überschneidung Ständer/Cover: %.3f mm³" % (st & cv).volume)
    print("Überschneidung Dichtung/Ständer: %.3f mm³ (soll 0 sein, Kragen hat Luft)" % (dt & st).volume)
    print("Überschneidung Dichtung/Cover: %.3f mm³" % (dt & cv).volume)
    if "--zeigen" in sys.argv:
        from ocp_viewer import show, Camera
        import bauteile
        show(st, cv, dt, Compound(fuesse()), kabelstopfen(), sensorriegel(), bauteile.display(), bauteile.lautsprecher(), bauteile.sensor(),
             names=["Staender", "Cover", "Dichtung_TPU", "Fuesse_TPU", "Kabelstopfen_TPU", "Sensorriegel_TPU",
                    "Display_Guition480", "Lautsprecher", "SHT3x"],
             colors=["#f2b630", "#5b9bd5"] + 2 * ["#333333"] + 2 * ["#d03030"] + 3 * [None],
             reset_camera=Camera.RESET)
