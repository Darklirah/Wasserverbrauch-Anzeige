"""Zeichnet ../bilder/stecker_p1.svg und ../bilder/umbau_platine.svg: Rückseite des Display-Boards mit den Umbaustellen (vereinfacht, nur Ziffern und Pin-Namen, daher für beide Sprachen)."""
s=[]
def r(x,y,w,h,f="#fff",c="#44525e",b=1.5,rx=3,x2=""): s.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{rx}" fill="{f}" stroke="{c}" stroke-width="{b}" {x2}/>')
def t(x,y,a,g=15,c="#1b2430",an="middle",w=400): s.append(f'<text x="{x}" y="{y}" font-size="{g}" fill="{c}" text-anchor="{an}" font-weight="{w}">{a}</text>')
def nr(x,y,n): s.append(f'<circle cx="{x}" cy="{y}" r="14" fill="#b3261e"/>');t(x,y+6,n,17,"#fff",w=700)
def li(d,c="#44525e",b=1.5,e=""): s.append(f'<path d="{d}" fill="none" stroke="{c}" stroke-width="{b}" {e}/>')
G,R="#2e8b57","#c62828"
r(20,20,560,580,"#f3efe0",rx=10,b=2)
r(220,125,115,165,"#d9dee2");t(277,200,"ESP32-S3",17,w=600)                         # Modul
r(20,95,90,95,"#e6e9ec");t(65,148,"SD",15,"#56646f")
r(208,375,145,38,"#e6e9ec");t(280,400,"LCD",15,"#56646f")
r(195,30,30,24,"#e6e9ec");t(210,72,"BOOT",12,"#56646f");r(360,30,30,24,"#e6e9ec");t(375,72,"RST",12,"#56646f")
r(12,212,34,48,"#fff",G,3);t(54,232,"P7",15,an="start",w=600);t(54,249,"speak",13,"#56646f","start")
r(112,220,42,40,"#d9dee2");t(133,245,"U4",13)
r(12,322,48,52,"#e6e9ec");t(68,353,"USB-C",14,an="start")
for i in range(3):                                                                    # Brücken
    r(166,222+i*21,11,14,G,G,1);r(186,222+i*21,11,14,"#fff",R,2)
r(159,214,45,68,"none","#b3261e",1.5,5)
r(540,165,28,78,"#fff",G,3)                                                           # P1
for i,a in enumerate(("GND","RX","TX","+5V")): t(532,180+i*19,a,13,an="end");s.append(f'<circle cx="554" cy="{176+i*19}" r="3.5" fill="#44525e"/>')
t(554,157,"P1",15,w=600)
r(420,380,50,90,"#fff",R,3)                                                           # H1
t(445,372,"H1",15,w=600)
for i,(a,b) in enumerate((("GND","GND"),("GPIO40","RXD"),("GPIO2","TXD"),("GPIO1","5V"))):
    y=392+i*21
    for x in(434,456): r(x-4,y-4,8,8,"#44525e",b=0,rx=1)
    t(414,y+5,a,12,an="end");t(476,y+5,b,12,an="start")
li("M416 376L474 474M474 376L416 474",R,3)
r(452,204,20,16,"#fff",R,2);li("M449 201L475 223M475 201L449 223",R,2.5);t(462,197,"Q1",13,w=600);r(457,226,10,9,"#b9a25a","#8a7637",1,1);s.append(f'<circle cx="473" cy="95" r="7" fill="#b9a25a" stroke="#8a7637"/>');t(473,80,"S3",13,w=600);li("M473 95L488 112V231H463",G,4);nr(444,95,6);nr(436,212,5)
nr(90,205,1);nr(181,199,2);nr(500,425+65,3);nr(554,262,4)
# Detail Brücken
li("M204 248L628 120M204 282L628 372","#b3261e",1.2,'stroke-dasharray="5 4"')
r(628,100,232,292,"#fff","#b3261e",1.5,8)
for i,(a,b) in enumerate((("R21","R25"),("R23","R27"),("R22","R26"))):
    y=130+i*82
    r(690,y,28,46,G,G,1);t(680,y+29,a,17,G,"end",700)
    r(772,y,28,46,"#fff",R,2.5,3,'stroke-dasharray="5 4"');t(810,y+29,b,17,R,"start",700)
    li(f"M764 {y+23}H728",G,3,'marker-end="url(#w)"')
t(744,382,"0 Ω",14,"#56646f")
# Detail Anschluss Sensor
for i,(a,b,c) in enumerate((("GND","GND","#1b2430"),("RX · GPIO44","SCL","#c79a00"),("TX · GPIO43","SDA","#158a6f"),("„+5V“ = 3V3","VIN","#c62828"))):
    y=452+i*34
    t(738,y+5,a,14,an="end");li(f"M748 {y}H800",c,4);t(810,y+5,b,15,an="start",w=600)
r(628,420,232,160,"none","#2e8b57",1.5,8);li("M568 204L628 430",G,1.2,'stroke-dasharray="5 4"')
t(640,412,"P1 → SHT31",15,an="start",w=600)
open("../bilder/umbau_platine.svg","w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" width="880" height="620" viewBox="0 0 880 620" font-family="Segoe UI,Arial,sans-serif"><defs><marker id="w" viewBox="0 0 10 10" refX="7" refY="5" markerWidth="5" markerHeight="5" orient="auto"><path d="M0 0L10 5L0 10z" fill="#2e8b57"/></marker></defs><rect width="880" height="620" fill="#fff"/>'+"".join(s)+"</svg>")

# ---------- Stecker P1 mit Belegung: ../bilder/stecker_p1.svg ----------
s.clear()
r(20,20,380,360,"#f3efe0",rx=10,b=2)
t(290,50,"▲ RST",14,"#56646f");t(290,368,"▼ BAT",14,"#56646f");t(368,98,"P1",20,w=700)
r(250,84,80,232,"#fbfbf8","#44525e",2.5,6);r(262,70,56,16,"#c9ced2",rx=2);r(262,314,56,16,"#c9ced2",rx=2)   # Gehäuse, Lötlaschen
r(276,104,40,192,"#e6e9ec","#44525e",1.5,4)
for i,(a,g,si,c,f) in enumerate((("GND","","GND","#1b2430","#1b2430"),("RX","GPIO44","SCL","#e0b400","#8a6d00"),("TX","GPIO43","SDA","#1a9c7c","#117a60"),("+5V","","VIN","#c62828","#c62828"))):
    y=128+i*48
    r(222,y-6,30,12,"#b9a25a","#8a7637",1,1)                                          # Lötkontakt
    t(212,y+6,a,18,an="end",w=700)
    if a=="+5V": li("M170 272H214",R,2.5);t(160,y+6,"3V3",18,R,"end",700)
    if g: t(160,y+6,g,17,"#56646f","end")
    li(f"M296 {y}H560",c,7,'stroke-linecap="round"');r(286,y-7,20,14,"#b9a25a","#8a7637",1,2)
    t(578,y+7,si,20,f,"start",700)
r(560,84,150,232,"none","#56646f",2,8);t(635,68,"SHT31",18,w=700)
open("../bilder/stecker_p1.svg","w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" width="740" height="400" viewBox="0 0 740 400" font-family="Segoe UI,Arial,sans-serif"><rect width="740" height="400" fill="#fff"/>'+"".join(s)+"</svg>")
