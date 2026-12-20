from teile import *
import numpy as np
st,gr=g.staender();cv=g.cover(gr);fu=g.fuesse();dk=b.display().children
S=3.2
def pfade(shape,blick,oben,lookat=(0,0,0)):
    vis,_=shape.project_to_viewport(tuple(np.array(lookat,float)+np.array(blick,float)*500),viewport_up=oben,look_at=lookat)
    out=[]
    for e in vis:
        n=2 if e.geom_type.name=="LINE" else max(6,min(60,int(e.length/0.4)))
        out.append("M"+"L".join("%.2f %.2f"%((e@t).X*S,-(e@t).Y*S) for t in np.linspace(0,1,n)))
    bb=[(float(a),float(c)) for p in out for a,c in [q.split() for q in p[1:].split("L")]]
    return out,(min(x for x,_ in bb),min(y for _,y in bb),max(x for x,_ in bb),max(y for _,y in bb))
teile=Compound(list(st.solids())+list(cv.solids())+[s for f in fu for s in f.solids()]+[s for k in dk if k.label in("Gehaeuse","Glas","Bild") for s in k.solids()])
svg=[]
def zeige(p,dx,dy): svg.append('<path transform="translate(%.1f %.1f)" d="%s" fill="none" stroke="#1b2430" stroke-width="1.1" stroke-linecap="round"/>'%(dx,dy," ".join(p)))
def txt(x,y,t,rot=0,c="#b3261e",w=400,s=17,a="middle"): svg.append('<text x="%.1f" y="%.1f" text-anchor="%s" font-size="%d" font-weight="%d" fill="%s" %s>%s</text>'%(x,y,a,s,w,c,'transform="rotate(%g %.1f %.1f)"'%(rot,x,y) if rot else "",t))
def mass(x1,y1,x2,y2,t,off,senk=False):
    """Maßlinie waagerecht (off = y der Linie) oder senkrecht (off = x der Linie)"""
    st='stroke="#b3261e" stroke-width="1"'
    if senk:
        svg.append('<path d="M%.1f %.1fH%.1fM%.1f %.1fH%.1f" %s opacity=".55"/>'%(x1,y1,off+(5 if off>x1 else -5),x2,y2,off+(5 if off>x2 else -5),st))
        svg.append('<path d="M%.1f %.1fV%.1f" %s marker-start="url(#p)" marker-end="url(#p)"/>'%(off,y1,y2,st)); txt(off-6,(y1+y2)/2,t,-90)
    else:
        svg.append('<path d="M%.1f %.1fV%.1fM%.1f %.1fV%.1f" %s opacity=".55"/>'%(x1,y1,off+(5 if off>y1 else -5),x2,y2,off+(5 if off>y2 else -5),st))
        svg.append('<path d="M%.1f %.1fH%.1f" %s marker-start="url(#p)" marker-end="url(#p)"/>'%(x1,off,x2,st)); txt((x1+x2)/2,off-6,t)
# Front
A,bA=pfade(teile,(0,-1,0),(0,0,1)); ax,ay=230,390
zeige(A,ax,ay); X=lambda v:ax+v*S; Z=lambda v:ay-v*S
txt(ax,36,"Vorderansicht",0,"#1b2430",600,18)
mass(X(-46.5),Z(0),X(46.5),Z(0),"93",Z(0)+52); mass(X(-46.5),Z(93.9),X(-46.5),Z(0),"94",X(-46.5)-22,True)
mass(X(-46.5),Z(93.9),X(-46.5),Z(-3),"97 mit Füßen",X(-46.5)-52,True)
# Seite rechts (Blick von +x): y nach rechts
B,bB=pfade(teile,(1,0,0),(0,0,1)); bx,by=470,390
zeige(B,bx,by); Y=lambda v:bx+v*S; tief=g.TIEFE+g.COV_DY
txt(Y(45),36,"Rechte Seite",0,"#1b2430",600,18)
mass(Y(0.64),Z(0),Y(92.1),Z(0),"91",Z(0)+52)
e0=g.ebene_front(0)
# Neigung
svg.append('<path d="M%.1f %.1fV%.1f" stroke="#b3261e" stroke-width="1" stroke-dasharray="6 4"/>'%(Y(0),Z(0),Z(70)))
r=58;import math
svg.append('<path d="M%.1f %.1fA%g %g 0 0 1 %.1f %.1f" fill="none" stroke="#b3261e"/>'%(Y(0),Z(r),r*S,r*S,Y(r*math.sin(math.radians(20))),Z(r*math.cos(math.radians(20)))))
txt(Y(5.5),Z(62),"20°")
u=e0.from_local_coords((46.5,g.USB_VG,-g.USB_W)); ux,uz=u.Y,u.Z
svg.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="#b3261e"/>'%(Y(ux)+10,Z(uz)-14,Y(62),Z(78))); txt(Y(63),Z(79),"USB-C-Loch 14 × 9",a="start")
# Rückseite senkrecht auf das Cover
n=tuple(g.N_R); C,bC=pfade(teile,n,tuple(-g.Y_R),tuple(g.LS_MITTE)); cx,cy=230,800
zeige(C,cx,cy); txt(cx,566,"Rückseite (senkrecht aufs Cover)",0,"#1b2430",600,18)
R=lambda v:cy+v*S
svg.append('<path d="M%.1f %.1fL%.1f %.1f" stroke="#b3261e"/>'%(cx+46,cy-30,cx+95,cy-95)); txt(cx+92,cy-102,"61 Löcher Ø 2,8")
mass(cx-46.5*S,bC[3]+cy-6,cx+46.5*S,bC[3]+cy-6,"93",bC[3]+cy+40)
# Unterseite
D,bD=pfade(teile,(0,0,-1),(0,1,0)); dx,dy=640,610
zeige(D,dx,dy+g.TIEFE*S+12); txt(dx,566,"Unterseite",0,"#1b2430",600,18)
print(bA,bB,bC,bD)
yy=lambda v: dy+g.TIEFE*S+12-v*S
mass(dx-36*S,yy(9),dx+36*S,yy(9),"72",yy(-13)); mass(dx+36*S,yy(g.TIEFE-9),dx+36*S,yy(9),"%.0f"%(g.TIEFE-18),dx+46.5*S+26,True)
txt(dx,yy(-13)+24,"Vier Füße Ø 10, Vorderkante unten im Bild",0,"#1b2430",400,13)
open("out/masszeichnung.svg","w",encoding="utf-8").write('<svg xmlns="http://www.w3.org/2000/svg" width="860" height="1010" viewBox="0 0 860 1010" font-family="Segoe UI,Arial,sans-serif"><defs><marker id="p" viewBox="0 0 10 10" refX="10" refY="5" markerWidth="8" markerHeight="8" orient="auto-start-reverse"><path d="M0 1.5L10 5L0 8.5z" fill="#b3261e"/></marker></defs><rect width="860" height="1010" fill="#fff"/>'+"\n".join(svg)+"</svg>")
print(g.TIEFE,g.COV_DY,Z(0))
