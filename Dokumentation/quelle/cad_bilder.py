from teile import *; from render import Szene, tess, kanten
import render, pickle
n=g.N_R; f0=g.ebene_front(0); fv=f0.z_dir
def hx(c): return "#%02x%02x%02x"%tuple(int(x*255) for x in tuple(c)[:3])
st,gr=g.staender();cv=g.cover(gr);dt=g.dichtung();rg=g.sensorriegel();ks=g.kabelstopfen();fu=g.fuesse()
disp=b.display();ls=b.lautsprecher();se=b.sensor()
P={}
GR="#bdbdbd"
def V(u,v,w): return tuple(f0.from_local_coords((u,v,-w)))
ort=Plane(origin=g.ebene_front(g.W0).from_local_coords((g.UA,g.V0,0)),x_dir=f0.y_dir,z_dir=(-1,0,0)).location
from SHT3xx import sht3xx,PADS,T
FA=["#e02b2b","#222222","#f2c80f","#159a80"]
def ader(i,lang=1.0,chipseite=False):
    x,y=PADS[i]
    if chipseite: pts=[(x,y,-1),(x,y,1.2),(x,y-3,2.6),(x,y-12*lang,5)]
    else: pts=[(x,y,0.5),(x,y,-T-2.2),(x-1.5*lang,y,-T-5),(x-9*lang,y,-T-7.5)]
    p=Spline(*pts,tangents=[(0,0,1 if chipseite else -1),(0,-1,0.1) if chipseite else (-1,0,-0.15)])
    return sweep(Plane(origin=p@0,z_dir=p%0)*Circle(0.6),path=p)
# --- Gesamt
def ganz(s):
    s.add(st,"#e9e6df");s.add(cv,"#8fb4d6")
    for k in disp.children: s.add(k,hx(k.color))
    for f in fu: s.add(f,"#444444")
s=Szene();ganz(s);s.bild((0.55,-1,0.45),1000,datei="out/cad_vorn.png");s.bild((0.7,1,0.5),1000,datei="out/cad_hinten.png")
s.bild((-0.9,-0.8,0.4),1000,datei="out/cad_links.png")
# --- Explosion
ST="#f2b630"
s=Szene();s.add(st,ST);s.add(cv,F["cv"],tuple(n*95));s.add(dt,F["tpu"],tuple(n*28))
for k in ls.children: s.add(k,hx(k.color),tuple(n*55))
for k in disp.children: s.add(k,hx(k.color),tuple(fv*95))
for f in fu: s.add(f,"#444444",(0,0,-22))
s.add(rg,F["tpu"],tuple(fv*55));s.add(ks,F["tpu"],tuple(fv*45))
for k in se.children: s.add(k,hx(k.color),tuple(fv*30))
s.bild((-1,-0.55,0.45),1800,datei="out/explosion.png",rand=90)
def c(o,t): q=o.bounding_box().center(); return s.proj(q+t)
P["explosion"]=dict(disp=c(disp,fv*95),rg=c(rg,fv*55),ks=c(ks,fv*45),se=c(se,fv*30),st=s.proj((-46,55,78)),ls=c(ls,n*55),dt=s.proj(tuple(g.LS_MITTE+n*28-g.Y_R*20-n*3)),cv=s.proj(tuple(g.LS_MITTE+n*95-g.Y_R*35)),fu=c(fu[0],Vector(0,0,-22)))
# --- Druck: Ständer in Drucklage mit Stützen
er=g.ebene_rueck(0)
ring=er*Pos(0,0,-g.P_T/2)*(Cylinder(g.R_P-g.LS_FASE,g.P_T)-Cylinder(g.BOHR_D/2,g.P_T))
ring-=er*Pos(0,g.R_P/2,-g.P_T/2)*Box(g.ANSCHL_L,g.R_P,g.P_T+1)
kb=(er*Pos(0,g.LS_S-4,-0.75)*Box(14,8,1.5))&gr
pe=g.druckebene("Staender");L=pe.to_local_coords
sst,sr,sk=L(st),L(ring),L(kb)
s=Szene();s.add(sst,ST);s.add(sr,F["sup"]);s.add(sk,F["sup"])
s.bild((0.35,0.55,-1),1300,datei="out/stuetzen_unten.png",oben=(0,0,1),rand=60);P["st_unten"]=dict(ring=s.proj(L(Vector(*(er*Pos(0,-19.3,0)).position)) if 0 else tuple(sr.bounding_box().center()+Vector(0,0,-2))),kerbe=s.proj(tuple(sk.bounding_box().center())),nase=s.proj((39+1.7,0,0)))
bett=Pos(0,0,-1)*Box(150,130,2)
bb=sst.bounding_box()
s=Szene();s.add(Pos(bb.center().X,bb.center().Y,-1)*Box(130,110,2),"#9aa3ab");s.add(sst,ST);s.add(L(cv).moved(Pos(0,0,0)) if 0 else Box(.1,.1,.1),"#9aa3ab",kante=False)
s.bild((0.6,1,0.6) if bb.center().Y<0 else (0.6,-1,0.6),1100,datei="out/drucklage_st.png");print("druck",bb)
# Schnitt durch Lautsprecherring
def schnitt(s,shape,halb,farbe,hell,achse,wert,tol=1e-3):
    k=shape&halb
    if k is None or not (k.faces() if hasattr(k,"faces") else [f for q in k for f in q.faces()]): return
    s.add(k,farbe)
    for f in k.faces():
        q=f.center(); nn=f.normal_at()
        if abs(abs(nn.dot(achse))-1)<1e-4 and abs(q.dot(achse)-wert)<tol:
            s.t.append((tess(f)+np.array(tuple(achse))*0.02,render.hexc(hell)))
import numpy as np
X=Vector(1,0,0)
halb=Pos(-200,0,0)*Box(400,400,400)
s=Szene();schnitt(s,sst,halb,"#c98f12","#f6c452",X,0);schnitt(s,sr,halb,"#2c8a50",F["sup"],X,0);schnitt(s,sk,halb,"#2c8a50",F["sup"],X,0)
s.add(Pos(-60,bb.center().Y,-1)*Box(120,110,2),"#9aa3ab")
s.bild((1,0,0),1300,datei="out/stuetzen_schnitt.png",rand=30);
P["schnitt_druck"]={k:s.proj(v) for k,v in dict(ring1=(0,19.2,2),ring2=(0,-19.2,2),kerbe=tuple(sk.bounding_box().center()),bett=(0,0,-1),dom=(0,0,0)).items()}
P["sk"]=str(sk.bounding_box())
render.STEP=0.02; s.k=[]; [s.k.append(kanten(q&halb)) for q in (sst,sr,sk)]; render.STEP=0.12
s.bild((1,0,0),1300,hoehe=620,ausschnitt=((0,0,5),70,22),datei="out/stuetzen_detail.png",rand=0)
P["detail_druck"]={k:s.proj(v) for k,v in dict(r1=(0,19.2,2),r2=(0,-19.2,2),k=tuple(sk.bounding_box().center()),a1=(0,21.25,0),a2=(0,18.3,4.2)).items()}
# --- Schnitt Gesamt montiert
s=Szene();schnitt(s,st,halb,"#c98f12","#f6c452",X,0);schnitt(s,cv,halb,"#3c76ab","#8fc0ea",X,0);schnitt(s,dt,halb,"#a02a22","#e8574d",X,0)
for k in list(disp.children)+list(ls.children): schnitt(s,k,halb,hx(k.color),hx(k.color),X,0)
for f in fu: s.add(f&halb,"#444444") if f.bounding_box().max.X<0 else None
s.bild((1,0,0),1300,datei="out/schnitt_gesamt.png",rand=60)
P["schnitt_gesamt"]={k:s.proj(v) for k,v in dict(disp=V(0,50,7),frei=V(0,50,16),kammer=(0,40,18),ls=tuple(g.LS_MITTE-n*14),dt=tuple(g.LS_MITTE+g.Y_R*20.6-n*3),cv=tuple(g.LS_MITTE-g.Y_R*40+n*1.5),gitter=tuple(g.LS_MITTE+n*2.5),fuss=(-36,9,-2),stand=(0,35,1.5),kerbe=tuple(g.LS_MITTE+g.Y_R*42)).items()}
# --- Innenansicht von vorn
s=Szene();s.add(st,ST);s.add(rg,F["tpu"]);s.add(ks,F["tpu"])
for k in se.children: s.add(k,hx(k.color))
for i in range(4): s.add(ort*ader(i),FA[i],kante=False)
s.bild((0.35,-1,0.5),1200,datei="out/innen.png",rand=30)
P["innen"]=dict(rg=c(rg,Vector(0,0,0)),ks=c(ks,Vector(0,0,0)),usb=s.proj(V(44,g.USB_VG,7.8)),an=s.proj(V(-20,9.5,13.6)))
render.STEP=0.02
# --- Sensorschnitt quer zu v
vc=g.V0+PADS[2][0]
hv=g.quader_front(-200,200,vc-200,vc,-200,200)
vd=Vector(*f0.y_dir); wert=Vector(*V(0,vc,0)).dot(vd)
s=Szene();schnitt(s,st,hv,"#c98f12","#f6c452",vd,wert);schnitt(s,rg,hv,"#a02a22","#e8574d",vd,wert)
for k in se.children: schnitt(s,k,hv,hx(k.color),hx(k.color),vd,wert)
for k in disp.children: schnitt(s,k,hv,hx(k.color),hx(k.color),vd,wert)
for i in (0,1,2): s.add((ort*ader(i))&hv,FA[i],kante=False)
s.bild(tuple(vd),1400,hoehe=950,oben=tuple(-fv),ausschnitt=(V(-38,vc,19),27,18.3),datei="out/sensor_schnitt.png",rand=0,kdicke=2)
P["sensor_schnitt"]={k:s.proj(v) for k,v in dict(platine=V(g.UA+.7,vc,26),chip=V(g.UA-.4,vc,g.CW0+1.2),riegel=V(-41.5,vc,14.6),schlitz=V(-46,vc,g.CW0+1.2),ader=V(-37.5,vc,18.4),disp=V(-35,vc,9),frei=V(-33,vc,16),loet=V(g.UA-.5,vc,18.4),wand=V(-36,vc,20)).items()}
# --- Platine mit Adern: richtig/falsch
def platine(chip,rie=False):
    s=Szene()
    for k in sht3xx().children: s.add(k,hx(k.color))
    for i in range(4): s.add(ader(i,1.0,chip) if chip else ader(i,0.9),FA[i],kante=False)
    if rie: s.add(rg.moved(ort.inverse()),F["tpu"])
    return s
platine(False,True).bild((0.9,-0.75,-0.75),900,hoehe=700,datei="out/platine_richtig.png",oben=(0,1,0.3))
platine(False,True).bild((0.5,-0.8,1.2),900,hoehe=700,datei="out/platine_richtig2.png",oben=(0,1,0))
# --- Kleinteile in Drucklage
for nm,o,e,bl in (("Dichtung",dt,"Dichtung",(0.4,-1,0.9)),("Kabelstopfen",ks,"Kabelstopfen",(0.6,-1,0.7)),("Sensorriegel",rg,"Sensorriegel",(0.8,-1,0.8)),("Fuss",fu[0],"Fuss",(0.5,-1,0.7)),("Cover",cv,"Cover",(0.5,-1,0.9))):
    s=Szene();s.add(g.druckebene(e).to_local_coords(o),F["cv"] if nm=="Cover" else F["tpu"] if nm!="Fuss" else "#666666")
    s.bild(bl,700,hoehe=480,datei=f"out/teil_{nm}.png",rand=30)
pickle.dump(P,open("punkte.pkl","wb"))
for k,v in P.items(): print(k,v)
for k,o in dict(st=st,cv=cv,ks=ks,rg=rg,dt=dt,fu=fu[0]).items(): print(k,o.volume/1000)
