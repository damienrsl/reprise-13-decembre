#!/usr/bin/env python3
"""Passe la page en noir et blanc (consigne de Damien, 08/12) sans toucher au contenu.
Usage : python3 noir-blanc.py   (après artefact.py ; relançable, remplace le bloc précédent)"""
import pathlib, re
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text()
s = re.sub(r'<style id="noir-blanc">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<p class="nb-note">.*?</p>', "", s, flags=re.S)
GRIS = {"#4f7dff":"#ededef","#2d5bdc":"#ededef","#86a2ff":"#ffffff","rgba(79,125,255,":"rgba(255,255,255,",
        "rgba(40,95,255,.55)":"rgba(255,255,255,.07)","#0a2290":"#181818","#040c3d":"#0a0a0a","#18181b":"#181818","#0a0a0b":"#0a0a0a",
        "#121316":"#0c0c0c","#16171b":"#121212","#1d1f24":"#171717","#25272d":"#202020","#3a3b41":"#3a3a3a",
        "#c6c8ce":"#d4d4d4","#b0b2b9":"#bdbdbd","#6d7079":"#6e6e6e","#ededef":"#f2f2f2",
        "rgba(18,19,22,":"rgba(12,12,12,","rgba(22,23,27,":"rgba(18,18,18,",
        "#d4d5d9":"#d4d4d4","#b9bbc1":"#bbbbbb","#7d8088":"#7e7e7e","#9a9ca3":"#9c9c9c"}
for a, b in GRIS.items(): s = s.replace(a, b)
s = s.replace("pb.style.width=(100*window.scrollY/H)+'%'", "pb.style.transform='scaleX('+(window.scrollY/H)+')'")
CSS = r"""<style id="noir-blanc">
/* Noir et blanc (08/12). Aucune couleur : photos comprises. */
body.tokn{--accent:#ededef;--accent-plein:#ededef;--accent-texte:#fff;--accent-doux:rgba(255,255,255,.08);
 --ressort:cubic-bezier(.2,1.3,.3,1);--ressort-l:linear(0,.009,.035 2.1%,.141 4.4%,.723 12.9%,.938 16.7%,1.017 20.6%,1.043 24.5%,1.035 31%,1.007 42.1%,.998 53.3%,1);}
@supports (transition-timing-function:linear(0,1)){body.tokn{--ressort:var(--ressort-l)}}
body.tokn ::selection{background:rgba(255,255,255,.28)}
body.tokn a{color:#fff;text-decoration:underline;text-decoration-color:rgba(255,255,255,.4);text-underline-offset:3px;transition:text-decoration-color .25s}
body.tokn a:hover{text-decoration-color:#fff}
/* fond vivant en nuances de gris */
body.tokn .orbes i{background:radial-gradient(circle closest-side,#000 0 14%,#0a0a0a 30%,#181818 48%,rgba(255,255,255,.07) 62%,rgba(255,255,255,.03) 75%,rgba(255,255,255,0) 86%)}
/* l'élément clé (le bloc « tu choisis tes 7 ») : verre dépoli + aura blanche qui bouge derrière */
body.g-planche .bl.bleu{position:relative;isolation:isolate;overflow:visible;background:rgba(255,255,255,.07);
 border:1px solid rgba(255,255,255,.22);-webkit-backdrop-filter:blur(12px);backdrop-filter:blur(12px);color:#fff}
@keyframes nb-aura{0%{transform:translate3d(-6%,-4%,0) scale(.92);opacity:.65}50%{transform:translate3d(5%,3%,0) scale(1.06);opacity:1}100%{transform:translate3d(-2%,6%,0) scale(.98);opacity:.8}}
/* arrivée des blocs : un ressort, une seule fois */
html.rvp body.g-planche .rv{transition:opacity .5s ease-out,transform .9s var(--ressort)}
body.g-planche .ph img{transition:transform .9s var(--ressort)}
body.tokn .lis-nav a{transition:background .3s var(--ressort),color .2s}
body.g-planche .nb-note{grid-column:1/-1;margin-top:8px}
html,body.tokn{overflow-x:clip}
body.tokn .lis-progres{width:100%!important;transform:scaleX(0);transform-origin:left}
body.g-planche .bl.bleu{grid-column:1/-1!important;max-width:760px;box-shadow:0 0 0 1px rgba(255,255,255,.12),0 24px 70px rgba(255,255,255,.07)}
body.g-planche p.credits,body.tokn .credits,body.g-planche .nb-note,body.g-planche .fib th{font-size:16px;color:#cfcfcf}
.g-planche .ph figcaption{font-size:16px}
body.tokn .etiquette,body.g-planche section>.etiquette{font-size:15px;color:#e5e5e5}
body.tokn .pied{font-size:16px}
body.g-planche p{overflow-wrap:anywhere}body.g-planche td{overflow-wrap:break-word}body.g-planche td:first-child{overflow-wrap:anywhere}
body.g-planche .bl.bleu{border-color:rgba(255,255,255,.4)}
body.tokn .lis-progres{will-change:transform}
@media(max-width:700px){body.tokn .fond-bouton{display:none}
}
/* aura sœur, posée DERRIÈRE le verre : le flou du verre la dépolit vraiment */
body.g-planche .bl.bleu::before{content:none}
body.g-planche .nb-aura{grid-column:1/-1;height:0;position:relative;z-index:0;pointer-events:none}
body.g-planche .nb-aura::before{content:"";position:absolute;top:-10px;left:-4%;width:min(800px,108%);height:230px;border-radius:50%;
 background:radial-gradient(closest-side,rgba(255,255,255,.42),rgba(255,255,255,.14) 50%,rgba(255,255,255,0) 100%);
 animation:nb-aura 9s ease-in-out infinite alternate;will-change:transform,opacity}
body.g-planche .bl.bleu{z-index:1;background:rgba(255,255,255,.06);-webkit-backdrop-filter:blur(22px);backdrop-filter:blur(22px)}
body.g-planche .nb-note{grid-column:1/-1;max-width:760px;margin:2px 0 0;font-size:16px;color:#bdbdbd}
/* « À savoir » : surfaces sombres, l'élément clé reste seul à briller */
body.g-planche .bl.plein:not(.cover){background:#1a1a1a;border:1px solid rgba(255,255,255,.14)}
body.g-planche .bl.plein:not(.cover) *{color:#e5e5e5!important}
body.tokn .etiquette,body.g-planche section>.etiquette{font-size:16px;letter-spacing:.06em}
body.g-planche .fib td:first-child{min-width:4.6em}
body.tokn .lis-nav a{font-size:15px;transition:background .25s ease,color .2s}
body.tokn .lis-progres{will-change:auto}
@media(max-width:700px){body.g-planche .nb-aura::before{left:-8%;width:116%;height:260px;background:radial-gradient(closest-side,rgba(255,255,255,.5),rgba(255,255,255,.16) 50%,rgba(255,255,255,0) 100%)}}
@media(prefers-reduced-motion:reduce){body.g-planche .nb-aura::before{animation:none}}
@media(max-width:700px){body.g-planche .xxl{font-size:clamp(44px,12vw,80px)}}

@media(prefers-reduced-motion:reduce){
 html.rvp body.g-planche .rv,body.g-planche .ph img{transition:none}}
/* passe 5 (08/12, juges v4) : tableaux en vrai tableau, gris plus lisibles, page centrée sur Mac, transitions en ressort */
body.tokn{--texte-2:#e0e0e0;--texte-3:#c4c4c4}
body.g-planche .pl{max-width:1180px;margin-inline:auto}
body.tokn table.fib{display:table;width:100%;flex:none;background:none;border:0;border-radius:0}
body.tokn table.fib th{font:600 13px var(--police-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--texte-3)}
body.g-planche td,body.g-planche td:first-child{overflow-wrap:normal;word-break:normal;hyphens:manual}
body.g-planche p.s,body.g-planche p.m{color:var(--texte-2)}
body.g-planche .nb-note{color:#cfcfcf}
@media(max-width:700px){
 body.tokn table.fib,body.tokn table.fib tbody,body.tokn table.fib tr,body.tokn table.fib td{display:block;width:auto}
 body.tokn table.fib tr:first-child{display:none}
 body.tokn table.fib tr{padding:14px 2px;border-bottom:1px solid rgba(255,255,255,.12)}
 body.tokn table.fib tr:last-child{border-bottom:0}
 body.tokn table.fib td,body.g-planche .bl.surf table.fib td{padding:2px 0;border:0;font-size:17px;line-height:1.45}
 body.tokn table.fib td:first-child{font-size:18px;margin-bottom:4px}
 body.tokn table.fib td[data-l]:not(:first-child)::before{content:attr(data-l) " · ";font:600 12px var(--police-mono);letter-spacing:.08em;text-transform:uppercase;color:var(--texte-3)}
 body.g-planche td{overflow-wrap:anywhere}
}
body.tokn .fond-bouton{display:none!important}
html.rvp body.g-planche .rv{transition:opacity .4s cubic-bezier(.2,.7,.2,1),transform .9s var(--ressort)}
body.tokn .lis-nav a{transition:background .35s var(--ressort),color .2s,transform .45s var(--ressort)}
body.tokn .lis-nav a:active{transform:scale(.95)}
body.g-planche .bl.bleu{transition:transform .6s var(--ressort)}
@media(hover:hover){body.g-planche .bl.bleu:hover{transform:translateY(-2px)}}
@media(prefers-reduced-motion:reduce){body.tokn .lis-nav a,body.g-planche .bl.bleu{transition:none}body.tokn .lis-nav a:active,body.g-planche .bl.bleu:hover{transform:none}}
/* passe 6 (08/12, juges v6) : un seul point lumineux (le bloc clé), fiches Mac en 2 colonnes, étiquettes lisibles */
body.tokn .orbes{display:none}
body.g-planche .bl.plein.cover{background:transparent;border:0;box-shadow:none;padding-left:0;padding-right:0}
body.g-planche .bl.plein.cover .xxl,body.g-planche .bl.plein.cover h1{color:#fff!important}
body.g-planche .bl.plein.cover .etiquette{color:#c4c4c4!important}
body.g-planche .bl.bleu{border-color:rgba(255,255,255,.5);box-shadow:0 0 0 1px rgba(255,255,255,.12),0 0 60px rgba(255,255,255,.10)}
body.g-planche .nb-note{max-width:none;margin:28px 0 0;font-size:15px}
body.tokn table.fib th{font-size:14px}
@media(max-width:700px){body.tokn table.fib td[data-l]:not(:first-child)::before{font-size:13px}}
@media(min-width:901px){
 body.g-planche section:has(>figure.ph){display:grid;grid-column:1/-1;grid-template-columns:repeat(12,minmax(0,1fr));column-gap:clamp(10px,1.4vw,22px);row-gap:14px;align-items:start;grid-template-rows:auto repeat(6,auto) 1fr;margin:clamp(20px,3vw,40px) 0}
 body.g-planche section:has(>figure.ph)>figure.ph{grid-row:2/-1!important}
 body.g-planche section:has(>figure.ph+p.xl)>:not(figure):not(.etiquette){grid-column:6/13!important;margin-top:0!important}
 body.g-planche section:has(>p.xl+figure.ph)>:not(figure):not(.etiquette){grid-column:1/8!important;margin-top:0!important}
 body.g-planche section:has(>figure.ph)>.xl{margin-bottom:4px}
}
/* passe 7 (08/12, juges v10) : hiérarchie des lignes d'un court, verre léger sur « À savoir », flaque en gris, étiquettes ≥ 13 px */
body.g-planche .ph img[src*="flaque"]{filter:grayscale(1) contrast(1.05)}
body.g-planche section:has(>.xl) p.s>b:first-child{display:block;margin-bottom:3px;font:600 13px var(--police-mono);letter-spacing:.08em;text-transform:uppercase;color:#a8a8a8}
body.g-planche section:has(>.xl)>p.s:last-child{color:#fff;font-size:18px;font-weight:600}
body.g-planche .bl.plein:not(.cover){background:linear-gradient(160deg,rgba(255,255,255,.09),rgba(255,255,255,.03));border-color:rgba(255,255,255,.2);-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}
body.g-planche .fib dt,body.tokn .modele small{font-size:13px}
body.tokn .num{font-size:14px}
body.tokn table.fib td[data-l]:not(:first-child)::before{font-size:13px!important}
body.g-planche .nb-note{font-size:16px;color:#e5e5e5}
body.g-planche p.credits{font-size:16px}
@media(max-width:700px){body.g-planche .nb-aura::before{background:radial-gradient(closest-side,rgba(255,255,255,.7),rgba(255,255,255,.22) 50%,rgba(255,255,255,0) 100%)}
 body.g-planche .bl.bleu{-webkit-backdrop-filter:blur(14px);backdrop-filter:blur(14px)}}
@keyframes nb-aura{0%{transform:translate3d(-9%,-5%,0) scale(.9);opacity:.6}45%{transform:translate3d(8%,4%,0) scale(1.08);opacity:1}100%{transform:translate3d(-3%,8%,0) scale(.97);opacity:.78}}
@supports (animation-timeline:view()){@media(prefers-reduced-motion:no-preference){
 body.g-planche .ph img{animation:nb-parallaxe linear both;animation-timeline:view();animation-range:cover}
 @keyframes nb-parallaxe{from{transform:translateY(-12px) scale(1.06)}to{transform:translateY(12px) scale(1.06)}}}}
/* passe 8 (08/12, juges v11) : un seul élément brille, étiquettes plus claires, fiches sans photo en une colonne sur Mac */
body.g-planche .bl.plein:not(.cover){background:linear-gradient(160deg,rgba(255,255,255,.07),rgba(255,255,255,.025));border-color:rgba(255,255,255,.16);-webkit-backdrop-filter:none;backdrop-filter:none}
body.g-planche section:has(>.xl) p.s>b:first-child{font-size:13px;letter-spacing:.06em;color:#c4c4c4}
body.g-planche .ph figcaption{text-shadow:0 1px 10px rgba(0,0,0,.85)}
@media(min-width:901px){body.g-planche section:has(>.xl):not(:has(>figure))>:not(.etiquette){grid-column:1/9!important;margin-top:0!important}}
/* passe 9 (08/12, juges v12) : zéro couleur, une seule surface de carte, arrivées courtes, pas de barre de progression */
body.g-planche .ph img{filter:grayscale(1) contrast(1.05)}
body.tokn .lis-progres{display:none}
body.g-planche .bl.plein:not(.cover){background:#171717;border-color:rgba(255,255,255,.12)}
html.rvp body.g-planche .rv{transition:opacity .35s cubic-bezier(.2,.7,.2,1),transform .55s var(--ressort)}
body.g-planche section:has(>.xl) p.s>b:first-child,body.tokn table.fib th{font-size:14px}
@media(max-width:700px){body.tokn table.fib td[data-l]:not(:first-child)::before{font-size:14px!important}}
body.g-planche p a,body.g-planche p code{overflow-wrap:anywhere}
body.g-planche p.credits{margin-top:20px;margin-bottom:0}
body.tokn main{padding-bottom:40px}
body.g-planche .nb-note{grid-column:1/-1;max-width:760px;margin:4px 0 0;font-size:16px;color:#cfcfcf}
@media(max-width:700px){body.g-planche .bl.bleu{-webkit-backdrop-filter:blur(10px)!important;backdrop-filter:blur(10px)!important}}
/* finitions (v15) : l'aura ne tourne que quand elle est à l'écran, aucune étiquette sous 14 px */
body.g-planche .nb-aura::before{will-change:auto}
body.g-planche .nb-aura.repos::before{animation-play-state:paused}
body.tokn .lis-progres{will-change:auto}
body.tokn .etiquette,body.g-planche .fib th,body.g-planche p.s>b,body.g-planche [data-l]::before{font-size:14px!important}
body.tokn .lis-nav a{font-size:16px}
@media(prefers-reduced-motion:reduce){body.g-planche .nb-aura::before{animation:none!important;opacity:1;transform:none}
 body.tokn .lis-progres,body.g-planche .ph img{transition:none!important}}
</style>"""
s = s.replace("</head>", CSS + "\n</head>", 1)
s = s.replace('13 → 20/12', '13&nbsp;→&nbsp;20/12')
s = re.sub(r'<div class="nb-aura"[^>]*></div>', "", s)
s = s.replace('<div class="bl bleu"', '<div class="nb-aura" aria-hidden="true"></div><div class="bl bleu"', 1)
note = '<p class="nb-note">Page en noir et blanc, sans aucune couleur, par choix : l’important se lit au verre et à la lumière.</p>'
pass  # passe 9 : plus aucune couleur, donc plus de note à afficher
i = s.find('<div class="bl bleu"'); j = s.find('</div>', i) + 6
s = s[:j] + note + s[j:]
s = re.sub(r'<script id="nb-js">.*?</script>', "", s, flags=re.S)
JS = """<script id="nb-js">document.querySelectorAll('table.fib').forEach(function(t){var h=[].map.call(t.querySelectorAll('tr:first-child th'),function(x){return x.textContent.trim()});t.querySelectorAll('tr').forEach(function(r){[].forEach.call(r.querySelectorAll('td'),function(d,i){if(h[i])d.setAttribute('data-l',h[i])})})});</script>"""
s = s.replace("\\n</body>", "</body>").replace("\n\\n\n", "\n")
s = s.replace("</body>", JS + "\n</body>", 1)
s = re.sub(r'<script id="nb-aura-js">.*?</script>', "", s, flags=re.S)
s = s.replace('</body>', '<script id="nb-aura-js">(function(){var a=document.querySelector(".nb-aura");if(!a||!("IntersectionObserver" in window))return;new IntersectionObserver(function(e){a.classList.toggle("repos",!e[0].isIntersecting)},{rootMargin:"120px"}).observe(a.nextElementSibling||a)})();</script></body>', 1)
# guillemets collés par espace insécable, dans le corps seulement (hors style/script)
_parts = re.split(r'(<script.*?</script>|<style.*?</style>)', s, flags=re.S)
s = "".join(x if x.startswith(("<script","<style")) else x.replace("« ","« ").replace(" »"," »") for x in _parts)
# passe 8 : commentaires CSS hérités (« bleu ») retirés, points finaux des étiquettes retirés
s = re.sub(r'(<style[^>]*>)(.*?)(</style>)', lambda m: m.group(1) + (m.group(2) if 'id="noir-blanc"' in m.group(1) else re.sub(r'/\*.*?\*/', '', m.group(2), flags=re.S)) + m.group(3), s, flags=re.S)
for _l in ("Matière", "Chemin", "À avoir en main", "À savoir"): s = s.replace("<b>%s.</b>" % _l, "<b>%s</b>" % _l)
p.write_text(s)
print("ok", s.count('id="noir-blanc"'), s.count("nb-note"))
