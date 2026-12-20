"""Schneidet die Fotos des Display-Umbaus zu und dreht sie wie in den Skizzen. Aufruf: py platinenfotos.py <Fotoordner>"""
import sys
from PIL import Image,ImageOps
for n,name,b,d in ((35,"foto_umbau_ton",(500,480,1060,1060),90),(37,"foto_umbau_h1",(0,830,480,1290),90),(39,"foto_umbau_q1",(380,560,1300,1250),180),(40,"foto_umbau_bruecke",(600,780,1290,1330),90),(34,"foto_umbau_p1",(0,560,1500,1860),180)):
    i=ImageOps.exif_transpose(Image.open(f"{sys.argv[1]}/{n}.jpg")).convert("RGB").crop(b).rotate(d,expand=True)
    f=1000/i.width; i=i.resize((1000,round(i.height*f)),Image.LANCZOS) if f>1 else i
    i.thumbnail((1200,1200)); i.save(f"../bilder/{name}.jpg",quality=86,optimize=True)
