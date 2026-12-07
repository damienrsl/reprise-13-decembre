#!/usr/bin/env python3
"""Passe la page en noir et blanc (consigne de Damien, 08/12) sans toucher au contenu.
Usage : python3 noir-blanc.py   (après artefact.py ; relançable, remplace le bloc précédent)"""
import pathlib, re
p = pathlib.Path(__file__).with_name("index.html")
s = p.read_text()
s = re.sub(r'<style id="noir-blanc">.*?</style>', "", s, flags=re.S)
s = re.sub(r'<p class="nb-note">.*?</p>', "", s, flags=re.S)
CSS = r"""<style id="noir-blanc">
/* Noir et blanc (08/12). Seule couleur gardée : les photos produits, parce que la teinte du cuir ou du nubuck est l'information. */
body.tokn{--accent:#ededef;--accent-plein:#ededef;--accent-texte:#fff;--accent-doux:rgba(255,255,255,.08);
 --ressort:linear(0,.009,.035 2.1%,.141 4.4%,.723 12.9%,.938 16.7%,1.017 20.6%,1.043 24.5%,1.035 31%,1.007 42.1%,.998 53.3%,1);}
body.tokn ::selection{background:rgba(255,255,255,.28)}
body.tokn a{color:#fff;text-decoration:underline;text-decoration-color:rgba(255,255,255,.4);text-underline-offset:3px;transition:text-decoration-color .25s}
body.tokn a:hover{text-decoration-color:#fff}
/* fond vivant en nuances de gris */
body.tokn .orbes i{background:radial-gradient(circle closest-side,#000 0 14%,#0a0a0b 30%,#18181b 48%,rgba(255,255,255,.07) 62%,rgba(255,255,255,.03) 75%,rgba(255,255,255,0) 86%)}
/* l'élément clé (le bloc « tu choisis tes 7 ») : verre dépoli + aura blanche qui bouge derrière */
body.g-planche .bl.bleu{position:relative;isolation:isolate;overflow:visible;background:rgba(255,255,255,.07);
 border:1px solid rgba(255,255,255,.22);-webkit-backdrop-filter:blur(16px);backdrop-filter:blur(16px);color:#fff}
body.g-planche .bl.bleu::before{content:"";position:absolute;inset:-28% -18%;z-index:-1;border-radius:50%;pointer-events:none;
 background:radial-gradient(closest-side,rgba(255,255,255,.30),rgba(255,255,255,.12) 45%,rgba(255,255,255,0) 100%);
 animation:nb-aura 9s ease-in-out infinite alternate;will-change:transform,opacity}
@keyframes nb-aura{0%{transform:translate3d(-6%,-4%,0) scale(.92);opacity:.65}50%{transform:translate3d(5%,3%,0) scale(1.06);opacity:1}100%{transform:translate3d(-2%,6%,0) scale(.98);opacity:.8}}
/* arrivée des blocs : un ressort, une seule fois */
html.rvp body.g-planche .rv{transition:opacity .5s ease-out,transform .9s var(--ressort)}
body.g-planche .ph img{transition:transform .9s var(--ressort)}
body.tokn .lis-nav a{transition:background .3s var(--ressort),color .2s}
body.g-planche .nb-note{grid-column:1/-1;margin-top:8px;color:var(--texte-2);font-size:14px}
@media(prefers-reduced-motion:reduce){body.g-planche .bl.bleu::before{animation:none;opacity:.8}
 html.rvp body.g-planche .rv,body.g-planche .ph img{transition:none}}
</style>"""
s = s.replace("</head>", CSS + "\n</head>", 1)
note = '<p class="nb-note">Page en noir et blanc. Seule couleur : les photos des chaussures, parce que leur teinte est l’info.</p>'
s = s.replace('<p class="credits">', note + '<p class="credits">', 1)
p.write_text(s)
print("ok", s.count('id="noir-blanc"'), s.count("nb-note"))
