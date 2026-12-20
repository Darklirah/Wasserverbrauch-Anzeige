"""Erzeugt aus text_de.py, text_en.py und text_readme.py die Dokumente als Markdown und HTML.
Projektbeschreibung: Übersichtsseite plus eine HTML-Seite je Kapitel in ../kapitel, Bilder verlinkt. README: eine Seite mit eingebetteten Bildern."""
import base64,html,re
from pathlib import Path
Q=Path(__file__).resolve().parent; Z=Q.parent; H=[];M=[];TOC=[]; PFAD="bilder/"; SPRACHE="de"; NUMMERN=True; VERLINKT=False
NAMEN={"de":["zweck","funktionen","aufbau","umbau","druck","sensor","zusammenbau","bauteile"],"en":["purpose","features","design","modification","printing","sensor","assembly","parts"]}
def fmt(s):
    s=html.escape(s,quote=False); s=re.sub(r"!!(.+?)!!",r'<strong class="rot">\1</strong>',s); s=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",s); s=re.sub(r"!\[(.*?)\]\(([^)]+)\)",lambda m:f'<img class="kl" src="{uri(m[2])}" alt="{m[1]}" loading="lazy">',s); s=re.sub(r"\[(.+?)\]\(([^)]+)\)",r'<a href="\2">\1</a>',s); return re.sub(r"`(.+?)`",r"<code>\1</code>",s)
def uri(n):
    if VERLINKT: return "../bilder/"+n
    t={"png":"image/png","jpg":"image/jpeg","svg":"image/svg+xml"}[n.rsplit(".",1)[1]]
    return f"data:{t};base64,"+base64.b64encode((Z/"bilder"/n).read_bytes()).decode()
def kap(t):
    n=len(TOC)+1
    if TOC: H.append("</section>")
    TOC.append(t);H.append(f'<section id="k{n}"><h2>{f"<span>{n}</span>" if NUMMERN else ""}{fmt(t)}</h2>');M.append(f"\n## {n}. {t}\n" if NUMMERN else f"\n## {t}\n")
def h3(t): H.append(f"<h3>{fmt(t)}</h3>");M.append(f"\n### {t}\n")
def p(t): H.append(f"<p>{fmt(t)}</p>");M.append(t+"\n")
def ul(*a): H.append("<ul>"+"".join(f"<li>{fmt(x)}</li>" for x in a)+"</ul>");M.append("\n".join("- "+x for x in a)+"\n")
def leg(*a): H.append('<ol class="leg">'+"".join(f"<li>{fmt(x)}</li>" for x in a)+"</ol>");M.append("\n".join(f"{i}. {x}" for i,x in enumerate(a,1))+"\n")
def tab(kopf,*z):
    H.append('<div class="tab"><table><thead><tr>'+"".join(f"<th>{fmt(x)}</th>" for x in kopf)+"</tr></thead><tbody>"+"".join("<tr>"+"".join(f"<td>{fmt(x)}</td>" for x in r)+"</tr>" for r in z)+"</tbody></table></div>")
    M.append("| "+" | ".join(kopf)+" |\n|"+"---|"*len(kopf)+"\n"+"\n".join("| "+" | ".join(re.sub(r"(!\[.*?\]\()",r"\1"+PFAD,x) for x in r)+" |" for r in z)+"\n")
def note(art,kopf,t,*zeichen):
    """zeichen: (Datei, Beschreibung), …: Warnzeichen links im Kasten. !!Text!! im Text: fett und rot"""
    z='<div class="zeichen">'+"".join(f'<img src="{uri(n)}" alt="{b}">' for n,b in zeichen)+"</div>" if zeichen else ""
    H.append(f'<aside class="{art}{" mitz" if zeichen else ""}">{z}<div><strong>{fmt(kopf)}</strong><p>{fmt(t)}</p></div></aside>')
    M.append(("> [!CAUTION]\n" if art=="danger" else "")+("> "+" ".join(f"![{b}]({PFAD}{n})" for n,b in zeichen)+"\n>\n" if zeichen else "")+f"> **{kopf}**  \n> {t.replace("!!","**")}\n")  # GitHub und Gitea zeigen [!CAUTION] rot
def bild(*b,kl=""):
    """b: (Datei, Unterschrift)"""
    H.append(f'<div class="bilder n{len(b)} {kl}">'+"".join(f'<figure><a href="#" class="z"><img src="{uri(n)}" alt="{html.escape(t)}"></a><figcaption>{fmt(t)}</figcaption></figure>' for n,t in b)+"</div>")
    M.append("\n".join(f"![{t}]({PFAD}{n})\n*{t}*\n" for n,t in b))
def schritt(n,t,*a):
    H.append(f'<div class="schritt"><b>{n}</b><div><h3>{fmt(t)}</h3>');M.append(f"\n### {'Step' if SPRACHE=='en' else 'Schritt'} {n}: {t}\n")
    for f in a: f()
    H.append("</div></div>")
def code(t): H.append(f"<pre><code>{html.escape(t)}</code></pre>");M.append("```yaml\n"+t+"\n```\n")

CSS=""":root{color-scheme:light dark;--bg:#f4f6f7;--k:#fff;--t:#1c2731;--g:#56646f;--l:#d8dfe3;--a:#0b6b8a;--code:#eaf0f2}
@media(prefers-color-scheme:dark){:root{--bg:#12181c;--k:#1a2227;--t:#e6ecef;--g:#a1b0b9;--l:#33404a;--a:#6cc3de;--code:#25313a}}
*{box-sizing:border-box}html{scroll-behavior:smooth;scroll-padding-top:16px}body{margin:0;background:var(--bg);color:var(--t);font:17px/1.6 "Segoe UI",system-ui,sans-serif}
main{max-width:980px;margin:auto;padding:36px 20px 80px}header{margin-bottom:28px}h1{font-size:clamp(30px,5vw,44px);line-height:1.1;margin:0 0 10px;letter-spacing:-.02em;text-wrap:balance}header p{margin:0;color:var(--g);font-size:19px;max-width:62ch}
nav{display:flex;flex-wrap:wrap;gap:8px;margin:22px 0 0}nav a{border:1px solid var(--l);background:var(--k);border-radius:99px;padding:5px 14px;text-decoration:none;color:var(--t);font-size:15px}nav a:hover,nav a:focus-visible{border-color:var(--a);color:var(--a)}
section{background:var(--k);border:1px solid var(--l);border-radius:12px;padding:26px clamp(16px,4vw,36px) 30px;margin:0 0 24px}
h2{font-size:27px;line-height:1.2;margin:0 0 16px;display:flex;gap:14px;align-items:baseline}h2 span{color:var(--a)}h3{font-size:20px;margin:30px 0 8px;line-height:1.3}p,ul,ol{max-width:70ch}p{margin:0 0 12px}li{margin:4px 0}
code{background:var(--code);border-radius:4px;padding:1px 5px;font-size:.88em;overflow-wrap:anywhere}
.tab{overflow-x:auto;margin:14px 0 18px}table{border-collapse:collapse;width:100%;font-size:15.5px}th,td{text-align:left;vertical-align:top;padding:8px 12px 8px 0;border-bottom:1px solid var(--l)}th{color:var(--g);font-weight:600}
img.kl{width:96px;border-radius:6px;background:#fff}td:has(img.kl){width:112px}.bilder{display:grid;gap:16px;margin:18px 0;grid-template-columns:1fr}.n1{max-width:720px}.n1.breit{max-width:none}@media(min-width:640px){.n2{grid-template-columns:1fr 1fr}.n3{grid-template-columns:repeat(3,1fr)}.n4{grid-template-columns:repeat(4,1fr)}.n6{grid-template-columns:repeat(3,1fr)}}@media(max-width:639px){.n4,.n6{grid-template-columns:1fr 1fr}}
figure{margin:0}figure a{display:block;background:#fff;border:1px solid var(--l);border-radius:8px;overflow:hidden;cursor:zoom-in}img{display:block;width:100%;height:auto}.n2 img,.n3 img,.klein img{aspect-ratio:5/4;object-fit:contain}.n2 img:is([src*="jpeg"],[src$=".jpg"]),.n3 img:is([src*="jpeg"],[src$=".jpg"]){object-fit:cover}figcaption{font-size:14.5px;line-height:1.4;color:var(--g);margin-top:7px}
.leg{list-style:none;padding:0;counter-reset:n;margin:0 0 18px}.leg li{counter-increment:n;padding-left:36px;position:relative;margin:7px 0}.leg li:before{content:counter(n);position:absolute;left:0;top:2px;width:24px;height:24px;border-radius:50%;background:#b3261e;color:#fff;font-size:14px;font-weight:700;display:grid;place-items:center}
aside{border-radius:8px;padding:13px 18px;margin:18px 0;background:color-mix(in srgb,var(--c) 11%,var(--k));border:1px solid color-mix(in srgb,var(--c) 45%,var(--k))}aside p{margin:3px 0 0}.info{--c:#1976a8}.warn{--c:#c77700}.danger{background:#ffd9d9;border:6px solid #d01818;color:#2a0f0f;padding:15px 20px}.mitz{display:flex;gap:20px;align-items:center}.zeichen{flex:none;display:flex;flex-direction:column;gap:12px}.zeichen img{width:96px}.rot{color:#e00000;font-size:1.08em}@media(max-width:639px){.mitz{flex-direction:column;align-items:flex-start;gap:10px}.zeichen{flex-direction:row}}.danger>div>strong{display:block;color:#a80f0f;font-size:1.12em}.danger code{background:#fff3;color:inherit}.ok{--c:#2e8b57}
.schritt{display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;padding:18px 0 8px;border-top:1px solid var(--l)}.schritt>b{width:36px;height:36px;border-radius:50%;background:var(--a);color:var(--k);display:grid;place-items:center}.schritt h3{margin:4px 0 6px}@media(max-width:639px){.schritt{grid-template-columns:1fr;gap:8px}}
dialog{border:0;padding:0;max-width:96vw;max-height:96vh;background:#fff;border-radius:8px}dialog img{width:auto;max-width:96vw;max-height:96vh;min-width:min(90vw,700px);object-fit:contain;cursor:zoom-out}dialog::backdrop{background:#000b}
pre{background:var(--code);border-radius:8px;padding:12px 16px;overflow-x:auto;font-size:15px}pre code{padding:0;background:none}header .spr{font-size:16px;margin-top:10px}a{color:var(--a)}
.erkl{list-style:none;padding:0;margin:0;max-width:none}.erkl li{display:flex;gap:20px;align-items:center;margin:0 0 14px}.erkl li:last-child{margin:0}.erkl img{width:72px;flex:none}.inhalt{list-style:none;padding:0;margin:0}.inhalt li{margin:0;border-top:1px solid var(--l)}.inhalt li:first-child{border:0}.inhalt a{display:flex;gap:16px;padding:13px 0;font-size:19px;text-decoration:none;color:var(--t)}.inhalt a:hover,.inhalt a:focus-visible{color:var(--a)}.inhalt b{color:var(--a)}nav a[aria-current]{background:var(--a);border-color:var(--a);color:var(--k)}.blatt{justify-content:space-between;margin:0}
@media print{body{background:#fff;font-size:11pt}section{border:0;padding:0}nav{display:none}figure,aside,tr{break-inside:avoid}h2,h3{break-after:avoid}}"""
JS="""const d=document.querySelector('dialog'),g=d.firstElementChild;document.querySelectorAll('a.z').forEach(a=>a.onclick=e=>{e.preventDefault();const i=a.firstElementChild;g.src=i.src;g.alt=i.alt;d.showModal()});d.onclick=()=>d.close()"""

def seite(titel,kopf,inhalt):
    zu="Enlarged image" if SPRACHE=="en" else "Bild vergrößert"
    return f'<!DOCTYPE html><html lang="{SPRACHE}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{titel}</title><style>{CSS}</style></head><body><main><header>{kopf}</header>{inhalt}</main><dialog aria-label="{zu}"><img alt=""></dialog><script>{JS}</script></body></html>'

def lies(textdatei,pfad,nummern,verlinkt):
    global PFAD,NUMMERN,SPRACHE,VERLINKT
    PFAD,NUMMERN,VERLINKT=pfad,nummern,verlinkt; H.clear();M.clear();TOC.clear()
    exec(compile((Q/textdatei).read_text(encoding="utf-8"),textdatei,"exec"),globals()); H.append("</section>")

def beschreibung(textdatei,ziel):
    """Markdown in einer Datei, HTML als Übersicht und eine Seite je Kapitel"""
    lies(textdatei,"bilder/",True,True)
    en=SPRACHE=="en"; a,at=ANDERE; andere="de" if en else "en"
    name=lambda s,i:f"{s}_{i+1}_{NAMEN[s][i]}.html"
    teile=re.split(r'(?=<section id="k)',"\n".join(H))[1:]
    assert len(teile)==len(TOC)==len(NAMEN[SPRACHE]),"Kapitelnamen in NAMEN anpassen"
    ordner=Z/"kapitel"; ordner.mkdir(exist_ok=True)
    for alt in ordner.glob(SPRACHE+"_*.html"): alt.unlink()
    for i,teil in enumerate(teile):
        nav=f'<a href="../{ziel}.html">{"Contents" if en else "Übersicht"}</a>'+"".join(f'<a href="{name(SPRACHE,j)}" title="{html.escape(t)}"{" aria-current=page" if j==i else ""}>{j+1}</a>' for j,t in enumerate(TOC))
        vor=f'<a href="{name(SPRACHE,i-1)}">← {i}. {fmt(TOC[i-1])}</a>' if i else f'<a href="../{ziel}.html">← {"Contents" if en else "Übersicht"}</a>'
        nach=f'<a href="{name(SPRACHE,i+1)}">{i+2}. {fmt(TOC[i+1])} →</a>' if i+1<len(TOC) else f'<a href="../{ziel}.html">{"Contents" if en else "Übersicht"} →</a>'
        kopf=f'<p>{TITEL}</p><p class="spr"><a href="{name(andere,i)}">{at}</a></p><nav>{nav}</nav>'
        (ordner/name(SPRACHE,i)).write_text(seite(f"{i+1}. {TOC[i]} – {TITEL}",kopf,teil+f'<nav class="blatt">{vor}{nach}</nav>'),encoding="utf-8")
    liste="".join(f'<li><a href="kapitel/{name(SPRACHE,i)}"><b>{i+1}</b>{fmt(t)}</a></li>' for i,t in enumerate(TOC))
    kopf=f'<h1>{TITEL}</h1><p>{UNTER}</p><p class="spr"><a href="{a}.html">{at}</a></p>'
    zt,z1,z2,*zz=ZEICHEN
    legende=f'<section><h2>{zt}</h2><ul class="erkl">'+"".join(f'<li><img src="bilder/{n}" alt="{b}"><span>{fmt(t)}</span></li>' for n,b,t in zz)+"</ul></section>"
    legmd=f"\n## {zt}\n\n| {z1} | {z2} |\n|---|---|\n"+"".join(f"| ![{b}](bilder/{n}) | {t} |\n" for n,b,t in zz)
    foto="The finished device" if en else "Das fertige Gerät"
    (Z/f"{ziel}.html").write_text(seite(TITEL,kopf,legende+f'<section><h2>{"Contents" if en else "Inhalt"}</h2><ol class="inhalt">{liste}</ol></section><div class="bilder n1"><figure><a href="#" class="z"><img src="bilder/foto_vorn.jpg" alt="{foto}"></a></figure></div>'),encoding="utf-8")
    (Z/f"{ziel}.md").write_text(f"# {TITEL}\n\n[{at}]({a}.md)\n\n{UNTER}\n"+legmd+"\n".join(M),encoding="utf-8")

def readme():
    lies("text_readme.py","Dokumentation/bilder/",False,False); R=Z.parent
    nav="".join(f'<a href="#k{i}">{t.split(":")[0]}</a>' for i,t in enumerate(TOC,1))
    h=seite(TITEL,f"<h1>{TITEL}</h1><p>{UNTER}</p><nav>{nav}</nav>","\n".join(H))
    h=re.sub(r'href="([^":]+)\.md"',lambda m:f'href="{m[1]}.html"' if (R/f"{m[1]}.html").exists() else m[0],h)  # HTML verweist auf HTML
    (R/"README.html").write_text(h,encoding="utf-8")
    (R/"README.md").write_text(f"# {TITEL}\n\n{UNTER}\n"+"\n".join(M),encoding="utf-8")
beschreibung("text_de.py","Projektbeschreibung")
beschreibung("text_en.py","Projektbeschreibung_EN")
readme()
