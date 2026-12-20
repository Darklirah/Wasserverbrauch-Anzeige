import pickle,sys
from PIL import Image,ImageDraw,ImageFont,ImageOps
P=pickle.load(open("punkte.pkl","rb"))
F=lambda s,b=True:ImageFont.truetype("C:/Windows/Fonts/segoeui%s.ttf"%("b" if b else ""),s)
def nr(datei,ziel,orte,r=26,crop=None,br=None):
    """orte: Nr -> (Zielpunkt, Kreisversatz)"""
    im=Image.open("out/"+datei).convert("RGB");d=ImageDraw.Draw(im)
    for n,((x,y),(dx,dy)) in orte.items():
        a,b=x+dx,y+dy
        if dx or dy:
            d.line((a,b,x,y),fill="white",width=8);d.line((a,b,x,y),fill="#b3261e",width=4);d.ellipse((x-7,y-7,x+7,y+7),fill="#b3261e",outline="white",width=2)
        d.ellipse((a-r,b-r,a+r,b+r),fill="#b3261e",outline="white",width=3);d.text((a,b-1),str(n),font=F(int(r*1.2)),fill="white",anchor="mm")
    if crop: im=im.crop(crop)
    im.save("fin/"+ziel,optimize=True);print(ziel,im.size)
e=P["explosion"]
nr("explosion.png","explosion.png",{1:(e["cv"],(0,-110)),2:(e["ls"],(-60,-130)),3:(e["dt"],(-20,130)),4:((957,514),(0,-140)),5:(e["se"],(-20,170)),6:(e["rg"],(20,-170)),7:(e["ks"],(0,-140)),8:(e["disp"],(60,-60)),9:(e["fu"],(90,20))},r=32)
s=P["st_unten"]
nr("stuetzen_unten.png","stuetzen_unten.png",{1:((s["ring"][0]-105,s["ring"][1]-120),(-190,-150)),2:(s["kerbe"],(-110,110)),3:((461,306),(-120,-150))},r=34)
d=P["detail_druck"]; im=Image.open("out/stuetzen_detail.png"); print(im.size,d)
nr("stuetzen_detail.png","stuetzen_detail.png",{1:((640,365),(0,150)),2:((1000,324),(20,190)),3:((280,365),(-60,150)),4:((1072,330),(150,185))},r=28)
g=P["schnitt_gesamt"]
nr("schnitt_gesamt.png","schnitt_gesamt.png",{1:(g["disp"],(-190,-60)),2:(g["frei"],(-230,-260)),3:(g["kammer"],(0,60)),4:(g["ls"],(-110,-130)),5:(g["dt"],(130,60)),6:(g["cv"],(150,-20)),7:(g["gitter"],(150,-60)),8:(g["fuss"],(120,10))},r=34)
n=P["innen"]
nr("innen.png","innen.png",{1:(n["rg"],(-70,-130)),2:((285,420),(150,60)),3:(n["ks"],(-120,90)),4:((950,725),(110,100))},r=32)
q=P["sensor_schnitt"]
nr("sensor_schnitt.png","sensor_schnitt.png",{1:(q["schlitz"],(-160,0)),2:(q["chip"],(-260,120)),3:(q["platine"],(190,-30)),4:(q["loet"],(-230,100)),5:(q["ader"],(260,60)),6:(q["riegel"],(-260,60)),7:((1000,895),(190,-40))},r=32)
def foto(i,ziel,crop=None,rot=0,br=1400):
    im=ImageOps.exif_transpose(Image.open(f"{sys.argv[1]}/{i}.jpg")).convert("RGB")
    if rot: im=im.rotate(rot,expand=True)
    if crop: im=im.crop(crop)
    if im.width>br: im=im.resize((br,int(im.height*br/im.width)),Image.LANCZOS)
    im.save("fin/"+ziel,quality=84,optimize=True);print(ziel,im.size)
foto(22,"foto_vorn.jpg",(300,50,1900,1400));foto(23,"foto_rechts.jpg",(400,0,1800,1400))
foto(26,"foto_hinten.jpg",(150,0,1700,1150));foto(24,"foto_links.jpg",(350,0,2000,1500) if 0 else None,rot=-90)
foto(25,"foto_schlitze.jpg",(150,750,1500,1950))
foto(2,"foto_platine_rueck.jpg",(300,400,1100,1300));foto(3,"foto_platine_chip.jpg",(100,650,900,1550));foto(4,"foto_platine_seite.jpg",(350,250,1150,1150))
foto(5,"foto_innen.jpg",(0,740,1180,2000))
im=Image.open("fin/foto_innen.jpg").rotate(90,expand=True);im.save("fin/foto_innen.jpg",quality=86)
import shutil
for a in ("cad_vorn","cad_hinten","cad_links","platine_richtig","platine_richtig2","drucklage_st","teil_Cover","teil_Dichtung","teil_Fuss","teil_Kabelstopfen","teil_Sensorriegel"): Image.open(f"out/{a}.png").convert("RGB").save(f"fin/{a}.png",optimize=True)
shutil.copy("out/masszeichnung.svg","fin")
