"""Kleiner Z-Puffer-Renderer: Flächen schattiert, Modellkanten schwarz."""
import numpy as np, math
from PIL import Image
from build123d import Vector
def hexc(h): h=h.lstrip('#'); return np.array([int(h[i:i+2],16) for i in (0,2,4)],float)
def tess(shape,tol=0.05,ang=0.2):
    V=[];N=[]
    for f in shape.faces():
        p,t=f.tessellate(tol,ang)
        if not t: continue
        p=np.array([(q.X,q.Y,q.Z) for q in p]);t=np.array(t)
        V.append(p[t])
    return np.concatenate(V)
STEP=0.12
def kanten(shape,step=None):
    step=step or STEP
    out=[]
    for e in shape.edges():
        try:
            L=e.length
            n=max(2,int(L/step)); 
            if e.geom_type.name=="LINE":
                a,b=e@0,e@1; s=np.linspace(0,1,n)[:,None]
                out.append(np.array([a.X,a.Y,a.Z])*(1-s)+np.array([b.X,b.Y,b.Z])*s)
            else:
                m=min(n,max(12,int(L/0.5)))
                pts=np.array([tuple(e@x) for x in np.linspace(0,1,m)])
                q=np.linspace(0,m-1,n); i=np.minimum(q.astype(int),m-2); fr=(q-i)[:,None]
                out.append(pts[i]*(1-fr)+pts[i+1]*fr)
        except Exception as x: pass
    return np.concatenate(out) if out else np.zeros((0,3))
class Szene:
    def __init__(s): s.t=[]; s.k=[]
    def add(s,shape,farbe,tr=(0,0,0),kante=True,deck=1.0):
        s.t.append((tess(shape)+np.array(tr,float),hexc(farbe)))
        if kante: s.k.append(kanten(shape)+np.array(tr,float))
        return s
    def bild(s,blick,breite=1400,hoehe=None,rand=40,oben=(0,0,1),ss=2,ausschnitt=None,datei=None,kdicke=1):
        d=np.array(blick,float);d/=np.linalg.norm(d)      # vom Objekt zur Kamera
        r=np.cross(np.array(oben,float),d);r/=np.linalg.norm(r);u=np.cross(d,r)
        M=np.stack([r,u,d])
        alle=np.concatenate([t.reshape(-1,3) for t,_ in s.t])@M.T
        lo,hi=alle.min(0),alle.max(0)
        if ausschnitt:
            c=M@np.array(ausschnitt[0],float);w,h=ausschnitt[1:]
            lo=np.array([c[0]-w/2,c[1]-h/2,0]);hi=np.array([c[0]+w/2,c[1]+h/2,0])
        W=breite*ss
        sk=(W-2*rand*ss)/(hi[0]-lo[0])
        if hoehe: sk=min(sk,(hoehe*ss-2*rand*ss)/(hi[1]-lo[1]))
        H=hoehe*ss if hoehe else int((hi[1]-lo[1])*sk+2*rand*ss)
        ox=W/2-(lo[0]+hi[0])/2*sk; oy=H/2+(lo[1]+hi[1])/2*sk
        s.proj=lambda p:(float((M@np.array(tuple(p),float))[0]*sk+ox)/ss, float(oy-(M@np.array(tuple(p),float))[1]*sk)/ss)
        Z=np.full((H,W),-1e9);C=np.full((H,W,3),255.)
        L1=np.array([0.35,0.55,0.76]);L1/=np.linalg.norm(L1)
        for T,f in s.t:
            P=T@M.T
            n=np.cross(P[:,1]-P[:,0],P[:,2]-P[:,0]);ln=np.linalg.norm(n,axis=1);ok=ln>1e-9
            P,n,ln=P[ok],n[ok],ln[ok];n=n/ln[:,None]
            n=np.where(n[:,2:3]<0,-n,n)
            sh=0.42+0.58*np.clip(n@L1,0,1)
            X=P[:,:,0]*sk+ox;Y=oy-P[:,:,1]*sk;D=P[:,:,2]
            x0=np.floor(X.min(1)).astype(int);x1=np.ceil(X.max(1)).astype(int)+1
            y0=np.floor(Y.min(1)).astype(int);y1=np.ceil(Y.max(1)).astype(int)+1
            for i in range(len(P)):
                a,b,c,e=max(x0[i],0),min(x1[i],W),max(y0[i],0),min(y1[i],H)
                if a>=b or c>=e: continue
                (xa,xb,xc),(ya,yb,yc)=X[i],Y[i]
                det=(yb-yc)*(xa-xc)+(xc-xb)*(ya-yc)
                if abs(det)<1e-9: continue
                gx=np.arange(a,b)+.5;gy=(np.arange(c,e)+.5)[:,None]
                l1=((yb-yc)*(gx-xc)+(xc-xb)*(gy-yc))/det
                l2=((yc-ya)*(gx-xc)+(xa-xc)*(gy-yc))/det
                l3=1-l1-l2
                m=(l1>=-1e-6)&(l2>=-1e-6)&(l3>=-1e-6)
                z=l1*D[i,0]+l2*D[i,1]+l3*D[i,2]
                zz=Z[c:e,a:b]; m&=z>zz
                zz[m]=z[m]; C[c:e,a:b][m]=np.clip(f*sh[i],0,255)
        for K in s.k:
            if not len(K): continue
            Q=K@M.T;x=(Q[:,0]*sk+ox).astype(int);y=(oy-Q[:,1]*sk).astype(int);z=Q[:,2]
            for dx in range(-kdicke+1,kdicke+1):
              for dy in range(-kdicke+1,kdicke+1):
                xx,yy=x+dx,y+dy;m=(xx>=0)&(xx<W)&(yy>=0)&(yy<H)
                xx,yy,zz=xx[m],yy[m],z[m]; v=zz>Z[yy,xx]-0.25
                C[yy[v],xx[v]]=C[yy[v],xx[v]]*0.25
        im=Image.fromarray(C.astype(np.uint8)).resize((W//ss,H//ss),Image.LANCZOS)
        if datei: im.save(datei)
        return im
