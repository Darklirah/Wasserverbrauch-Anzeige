"""Entzerrt Fotos der Anzeige auf das Quadrat des Glasrahmens. Aufruf: py anzeige_fotos.py <Fotoordner>"""
import sys,numpy as np
from PIL import Image,ImageOps
S,R=900,14      # Ausgabegröße, Rand um das Glas
ECK={ # Foto: Name, Glasecken oben links, oben rechts, unten rechts, unten links
28:("wasser",(150,590),(1270,522),(1368,1700),(163,1750)),30:("alarm",(115,540),(1310,475),(1410,1728),(125,1772)),
27:("musik",(25,482),(1250,418),(1313,1675),(55,1710)),33:("radio",(183,608),(1260,582),(1293,1670),(195,1692)),
31:("auswahl_radio",(138,568),(1255,515),(1305,1672),(155,1682)),32:("auswahl_listen",(130,525),(1262,485),(1302,1630),(153,1660))}
for i,(n,*q) in ECK.items():
    im=ImageOps.exif_transpose(Image.open(f"{sys.argv[1]}/{i}.jpg")).convert("RGB"); f=im.width/1500
    z=[(R,R),(S-R,R),(S-R,S-R),(R,S-R)];A=[];B=[]
    for (x,y),(u,v) in zip(z,q):
        u,v=u*f,v*f;A+=[[x,y,1,0,0,0,-u*x,-u*y],[0,0,0,x,y,1,-v*x,-v*y]];B+=[u,v]
    im.transform((S,S),Image.PERSPECTIVE,np.linalg.solve(np.array(A,float),np.array(B,float)),Image.BICUBIC).save(f"../bilder/anzeige_{n}.jpg",quality=86,optimize=True)
