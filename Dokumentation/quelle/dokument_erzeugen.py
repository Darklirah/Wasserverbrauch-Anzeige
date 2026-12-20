"""Erzeugt aus text_de.py, text_en.py und text_readme.py die Dokumente als HTML (eigenständig) und Markdown."""
import base64,html,re
from pathlib import Path
Q=Path(__file__).resolve().parent; Z=Q.parent; H=[];M=[];TOC=[]; PFAD="bilder/"; SPRACHE="de"; NUMMERN=True
def fmt(s):
    s=html.escape(s,quote=False); s=re.sub(r"\*\*(.+?)\*\*",r"<strong>\1</strong>",s); s=re.sub(r"\[(.+?)\]\(([^)]+)\)",r'<a href="\2">\1</a>',s); return re.sub(r"`(.+?)`",r"<code>\1</code>",s)
def uri(n):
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
    M.append("| "+" | ".join(kopf)+" |\n|"+"---|"*len(kopf)+"\n"+"\n".join("| "+" | ".join(r)+" |" for r in z)+"\n")
def note(art,kopf,t): H.append(f'<aside class="{art}"><strong>{fmt(kopf)}</strong><p>{fmt(t)}</p></aside>');M.append(f"> **{kopf}**  \n> {t}\n")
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
.bilder{display:grid;gap:16px;margin:18px 0;grid-template-columns:1fr}.n1{max-width:720px}.n1.breit{max-width:none}@media(min-width:640px){.n2{grid-template-columns:1fr 1fr}.n3{grid-template-columns:repeat(3,1fr)}.n4{grid-template-columns:repeat(4,1fr)}.n6{grid-template-columns:repeat(3,1fr)}}@media(max-width:639px){.n4,.n6{grid-template-columns:1fr 1fr}}
figure{margin:0}figure a{display:block;background:#fff;border:1px solid var(--l);border-radius:8px;overflow:hidden;cursor:zoom-in}img{display:block;width:100%;height:auto}.n2 img,.n3 img,.klein img{aspect-ratio:5/4;object-fit:contain}.n2 img[src*="jpeg"],.n3 img[src*="jpeg"]{object-fit:cover}figcaption{font-size:14.5px;line-height:1.4;color:var(--g);margin-top:7px}
.leg{list-style:none;padding:0;counter-reset:n;margin:0 0 18px}.leg li{counter-increment:n;padding-left:36px;position:relative;margin:7px 0}.leg li:before{content:counter(n);position:absolute;left:0;top:2px;width:24px;height:24px;border-radius:50%;background:#b3261e;color:#fff;font-size:14px;font-weight:700;display:grid;place-items:center}
aside{border-radius:8px;padding:13px 18px;margin:18px 0;background:color-mix(in srgb,var(--c) 11%,var(--k));border:1px solid color-mix(in srgb,var(--c) 45%,var(--k))}aside p{margin:3px 0 0}.info{--c:#1976a8}.warn{--c:#c77700}.danger{--c:#c62828}.ok{--c:#2e8b57}
.schritt{display:grid;grid-template-columns:40px minmax(0,1fr);gap:16px;padding:18px 0 8px;border-top:1px solid var(--l)}.schritt>b{width:36px;height:36px;border-radius:50%;background:var(--a);color:var(--k);display:grid;place-items:center}.schritt h3{margin:4px 0 6px}@media(max-width:639px){.schritt{grid-template-columns:1fr;gap:8px}}
dialog{border:0;padding:0;max-width:96vw;max-height:96vh;background:#fff;border-radius:8px}dialog img{width:auto;max-width:96vw;max-height:96vh;min-width:min(90vw,700px);object-fit:contain;cursor:zoom-out}dialog::backdrop{background:#000b}
pre{background:var(--code);border-radius:8px;padding:12px 16px;overflow-x:auto;font-size:15px}pre code{padding:0;background:none}header .spr{font-size:16px;margin-top:10px}a{color:var(--a)}
@media print{body{background:#fff;font-size:11pt}section{border:0;padding:0}nav{display:none}figure,aside,tr{break-inside:avoid}h2,h3{break-after:avoid}}"""
JS="""const d=document.querySelector('dialog'),g=d.firstElementChild;document.querySelectorAll('a.z').forEach(a=>a.onclick=e=>{e.preventDefault();const i=a.firstElementChild;g.src=i.src;g.alt=i.alt;d.showModal()});d.onclick=()=>d.close()"""

def erzeuge(textdatei,ziel,pfad="bilder/",nummern=True):
    """ziel ohne Endung; schreibt .html und .md"""
    global PFAD,NUMMERN,SPRACHE
    PFAD,NUMMERN=pfad,nummern; H.clear();M.clear();TOC.clear()
    g=globals(); src=(Q/textdatei).read_text(encoding="utf-8"); exec(compile(src,textdatei,"exec"),g); H.append("</section>")
    a,at=g["ANDERE"]; lh=f'<p class="spr"><a href="{a}.html">{at}</a></p>' if a else ""; lm=f"[{at}]({a}.md)\n\n" if a else ""
    zu="Enlarged image" if SPRACHE=="en" else "Bild vergrößert"
    nav="".join(f'<a href="#k{i}">{f"{i}. " if nummern else ""}{t.split(":")[0]}</a>' for i,t in enumerate(TOC,1))
    ziel.with_suffix(".html").write_text(f'<!DOCTYPE html><html lang="{SPRACHE}"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TITEL}</title><style>{CSS}</style></head><body><main><header><h1>{TITEL}</h1><p>{UNTER}</p>{lh}<nav>{nav}</nav></header>'+"\n".join(H)+f'</main><dialog aria-label="{zu}"><img alt=""></dialog><script>{JS}</script></body></html>',encoding="utf-8")
    ziel.with_suffix(".md").write_text(f"# {TITEL}\n\n{lm}{UNTER}\n"+"\n".join(M),encoding="utf-8")
erzeuge("text_de.py",Z/"Projektbeschreibung")
erzeuge("text_en.py",Z/"Projektbeschreibung_EN")
erzeuge("text_readme.py",Z.parent/"README","Dokumentation/bilder/",False)
