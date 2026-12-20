"""Kleine Bilder für die Bauteilliste: CAD-Ansichten, Sensorfoto und einfache Zeichnungen nach ../bilder.
CAD-Ansichten nur mit: py bauteil_bilder.py cad"""
import sys
from pathlib import Path
from PIL import Image
B=Path(__file__).resolve().parent.parent/"bilder"; W,H=160,120
def klein(im,ziel):
    im=im.convert("RGB"); im.thumbnail((W,H),Image.LANCZOS); f=Image.new("RGB",(W,H),"white"); f.paste(im,((W-im.width)//2,(H-im.height)//2)); f.save(B/ziel)
if "cad" in sys.argv:
    import tempfile
    from teile import *; from render import Szene
    hx=lambda c:"#%02x%02x%02x"%tuple(int(x*255) for x in tuple(c)[:3])
    tmp=Path(tempfile.mkdtemp())
    def ansicht(teile,blick,ziel):
        s=Szene()
        for t,f in teile: s.add(t,f)
        s.bild(blick,900,datei=str(tmp/"a.png"),rand=20); klein(Image.open(tmp/"a.png"),ziel)
    st,gr=g.staender()
    ansicht([(st,"#f2b630")],(-1,-0.8,0.45),"klein_staender.png")
    ansicht([(k,hx(k.color)) for k in b.display().children],(-0.7,-1,0.35),"klein_display.png")
    ansicht([(k,hx(k.color)) for k in b.lautsprecher().children],(-1,-0.4,0.1),"klein_lautsprecher.png")
for a,z in (("teil_Cover","cover"),("teil_Dichtung","dichtung"),("teil_Kabelstopfen","kabelstopfen"),("teil_Sensorriegel","sensorriegel"),("teil_Fuss","fuss")): klein(Image.open(B/f"{a}.png"),f"klein_{z}.png")
klein(Image.open(B/"foto_platine_chip.jpg").crop((140,115,615,700)).rotate(90,expand=True),"klein_sensor.png")
def svg(n,inhalt): (B/f"klein_{n}.svg").write_text(f'<svg xmlns="http://www.w3.org/2000/svg" width="{W}" height="{H}" viewBox="0 0 160 120"><rect width="160" height="120" fill="#fff"/>{inhalt}</svg>\n',encoding="utf-8")
def kabel(farben):
    n=len(farben); h=n*13+12; y=60-h/2; s=""
    for i,f in enumerate(farben):
        a=y+12.5+i*13; e=60+(i-(n-1)/2)*22
        s+=f'<path d="M52 {a}C95 {a} 95 {e} 138 {e}" fill="none" stroke="{f}" stroke-width="6"/><path d="M138 {e}h14" stroke="#b9bfc4" stroke-width="3.5"/>'
    s+=f'<rect x="16" y="{y}" width="38" height="{h}" rx="3" fill="#f3f1ea" stroke="#555" stroke-width="2"/>'
    return s+"".join(f'<rect x="20" y="{y+9.5+i*13}" width="16" height="6" fill="#8a8f94"/>' for i in range(n))
svg("kabel4",kabel(["#e02b2b","#222","#f2c80f","#159a80"])); svg("kabel2",kabel(["#e02b2b","#222"]))
svg("draht",'<path d="M30 92C30 20 70 20 78 60S126 100 130 28" fill="none" stroke="#2f9e44" stroke-width="7"/><path d="M30 92v16M130 28V12" stroke="#b87333" stroke-width="4"/>')
svg("netzteil",'<path d="M78 62C118 62 98 100 122 100" fill="none" stroke="#333" stroke-width="5"/><rect x="26" y="30" width="54" height="64" rx="8" fill="#3a3f44" stroke="#111" stroke-width="2"/><path d="M42 30V10M64 30V10" stroke="#8a8f94" stroke-width="6" stroke-linecap="round"/><rect x="118" y="90" width="20" height="20" rx="4" fill="#3a3f44"/><rect x="138" y="94" width="13" height="12" rx="4" fill="#c3c8cc" stroke="#555"/><text x="53" y="60" font-family="Arial,sans-serif" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">5 V</text><text x="53" y="78" font-family="Arial,sans-serif" font-size="15" font-weight="700" fill="#fff" text-anchor="middle">3 A</text>')
svg("kleber",'<path d="M76 8h8l5 24H71Z" fill="#d7263d" stroke="#222" stroke-width="2"/><path d="M62 32h36v12l10 12v54H52V56l10-12Z" fill="#f4f4f2" stroke="#222" stroke-width="2"/><rect x="53" y="64" width="54" height="32" fill="#f2c80f"/><path d="M80 68c-7 10-9 13-9 17a9 9 0 0 0 18 0c0-4-2-7-9-17Z" fill="#fff" stroke="#222" stroke-width="1.5"/>')
svg("klebeband",'<circle cx="68" cy="58" r="46" fill="#e9e4d4" stroke="#555" stroke-width="2"/><circle cx="68" cy="58" r="37" fill="none" stroke="#c9c1a8" stroke-width="2"/><circle cx="68" cy="58" r="26" fill="#fff" stroke="#555" stroke-width="2"/><path d="M68 104h78" stroke="#d1c9b0" stroke-width="7"/><path d="M110 99h36" stroke="#d7263d" stroke-width="3"/>')
def spule(f,t): return f'<rect x="38" y="24" width="84" height="72" fill="{f}"/>'+"".join(f'<path d="M{x} 24v72" stroke="#0003" stroke-width="2"/>' for x in range(46,120,8))+f'<rect x="28" y="8" width="13" height="104" rx="5" fill="#5b6268"/><rect x="119" y="8" width="13" height="104" rx="5" fill="#5b6268"/><rect x="50" y="46" width="60" height="28" rx="4" fill="#fff"/><text x="80" y="66" font-family="Arial,sans-serif" font-size="18" font-weight="700" fill="#222" text-anchor="middle">{t}</text>'
svg("petg",spule("#2b2f33","PETG")); svg("tpu",spule("#c8372d","TPU"))
