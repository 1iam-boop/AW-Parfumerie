"""Génère les dessins vectoriels (SVG) des produits dans assets/img/, à l'image des visuels fournis.

Utilisation (depuis la racine du dépôt) : python3 outils/dessins_produits.py
Les SVG restent nets à toutes les tailles, contrairement aux photos issues de captures d'écran.
"""

SERIF = "Didot, 'Bodoni 72', 'Bodoni MT', 'Playfair Display', Georgia, 'Times New Roman', serif"

CUIVRE = """<linearGradient id="cuivre" x1="0" x2="1"><stop offset="0" stop-color="#7d4329"/><stop offset=".3" stop-color="#d99a74"/>
<stop offset=".5" stop-color="#f6c9aa"/><stop offset=".72" stop-color="#b8714e"/><stop offset="1" stop-color="#6e3a22"/></linearGradient>"""
OR = """<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a7434"/><stop offset=".45" stop-color="#f0d08a"/><stop offset="1" stop-color="#a87b33"/></linearGradient>"""

# Logo Olfazeta : un « Z » doré à barres, puis le nom et la mention « Extrait De Parfum ».
def etiquette_olfazeta(couleur):
    return f"""<g fill="{couleur}">
<path d="M86 206h28v5l-20 21h20v5H86v-5l20-21H86z"/>
<path d="M89 213h7M104 230h7" stroke="{couleur}" stroke-width="1" opacity=".6"/>
<text x="100" y="262" text-anchor="middle" font-family="{SERIF}" font-size="21" letter-spacing=".5">olfazeta</text>
<text x="100" y="277" text-anchor="middle" font-family="{SERIF}" font-size="7.5" letter-spacing=".6">Extrait De Parfum</text>
<text x="74" y="296" text-anchor="middle" font-family="Arial, sans-serif" font-size="5.5" opacity=".85">70 mL ℮</text>
<text x="126" y="296" text-anchor="middle" font-family="Arial, sans-serif" font-size="5.5" opacity=".85">2.4 FL.OZ.</text></g>"""

FLACON = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 200 420" width="200" height="420">
<defs>{cuivre}{defs}
<linearGradient id="reflet" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity="0"/><stop offset=".5" stop-color="#fff" stop-opacity=".55"/><stop offset="1" stop-color="#fff" stop-opacity="0"/></linearGradient>
<clipPath id="bouchon"><path d="M36 16q0-8 8-8h112q8 0 8 8l-12 104H48z"/></clipPath>
<clipPath id="corps"><path d="M28 162q0-10 10-10h124q10 0 10 10l-11 236q-1 12-12 12H51q-11 0-12-12z"/></clipPath>
</defs>
<g clip-path="url(#bouchon)"><rect width="200" height="130" fill="url(#capFond)"/>{motif}
<rect x="52" y="0" width="22" height="130" fill="url(#reflet)" opacity=".7"/></g>
<path d="M36 16q0-8 8-8h112q8 0 8 8l-12 104H48z" fill="none" stroke="{capBord}" stroke-width="1.5"/>
<rect x="76" y="120" width="48" height="26" rx="2" fill="url(#cuivre)"/>
<rect x="93" y="126" width="14" height="14" rx="1.5" fill="#5a2e1a" opacity=".55"/>
<rect x="84" y="146" width="32" height="8" fill="url(#cuivre)" opacity=".85"/>
<g clip-path="url(#corps)"><rect y="150" width="200" height="270" fill="url(#corpsFond)"/>
<rect x="42" y="150" width="14" height="270" fill="#fff" opacity="{brillance}"/>
<rect x="150" y="150" width="22" height="270" fill="#000" opacity=".08"/>
{etiquette}</g>
<path d="M28 162q0-10 10-10h124q10 0 10 10l-11 236q-1 12-12 12H51q-11 0-12-12z" fill="none" stroke="{corpsBord}" stroke-width="1.5"/>
</svg>"""

FEMME = FLACON.format(cuivre=CUIVRE, capBord="#d8c3bf", corpsBord="#d9d9de", brillance=".75", etiquette=etiquette_olfazeta("#b8935a"),
    defs="""<linearGradient id="capFond" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#fbf6f5"/><stop offset=".5" stop-color="#efdfdc"/><stop offset="1" stop-color="#f7efed"/></linearGradient>
<linearGradient id="corpsFond" x1="0" x2="1"><stop offset="0" stop-color="#e4e4e8"/><stop offset=".3" stop-color="#fff"/><stop offset=".7" stop-color="#f4f4f6"/><stop offset="1" stop-color="#d9d9df"/></linearGradient>""",
    motif="""<g fill="none" stroke="#d7aeb0" stroke-linecap="round" opacity=".75"><path d="M30 30c30 10 40 0 70 14s50 6 80 18" stroke-width="2.2"/>
<path d="M20 70c25-8 45 10 70 4s40-20 90-6" stroke-width="1.4"/><path d="M60 100c20-14 50-6 70-20s30-4 50-10" stroke-width="2.6" opacity=".6"/>
<path d="M90 0c-6 20 8 34-2 54" stroke-width="1.2"/></g><ellipse cx="130" cy="48" rx="26" ry="10" fill="#e8c6c6" opacity=".45"/>""")

HOMME = FLACON.format(cuivre=CUIVRE, capBord="#2a1a12", corpsBord="#000", brillance=".14", etiquette=etiquette_olfazeta("#d4b273"),
    defs="""<linearGradient id="capFond" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#3b2518"/><stop offset=".6" stop-color="#22140d"/><stop offset="1" stop-color="#3a2416"/></linearGradient>
<linearGradient id="corpsFond" x1="0" x2="1"><stop offset="0" stop-color="#050505"/><stop offset=".25" stop-color="#2c2c2f"/><stop offset=".55" stop-color="#121214"/><stop offset="1" stop-color="#030303"/></linearGradient>
<filter id="flou"><feGaussianBlur stdDeviation="3.5"/></filter>""",
    motif="""<g filter="url(#flou)"><ellipse cx="70" cy="40" rx="22" ry="13" fill="#9a6a42" opacity=".75"/><ellipse cx="130" cy="30" rx="18" ry="10" fill="#7a4d2e" opacity=".8"/>
<ellipse cx="110" cy="78" rx="26" ry="12" fill="#a87448" opacity=".6"/><ellipse cx="50" cy="96" rx="16" ry="9" fill="#6b4126"/><ellipse cx="150" cy="90" rx="14" ry="11" fill="#8d5a35" opacity=".7"/>
<ellipse cx="95" cy="18" rx="12" ry="6" fill="#b07a4c" opacity=".6"/></g>""")

BRUME = """<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 120 420" width="120" height="420">
<defs><linearGradient id="g" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{haut}"/><stop offset="1" stop-color="{bas}"/></linearGradient>
<linearGradient id="vol" x1="0" x2="1"><stop offset="0" stop-color="#000" stop-opacity=".12"/><stop offset=".3" stop-color="#fff" stop-opacity=".35"/><stop offset=".6" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".15"/></linearGradient>
<linearGradient id="capot" x1="0" x2="1"><stop offset="0" stop-color="#dfe6e9" stop-opacity=".75"/><stop offset=".35" stop-color="#fff" stop-opacity=".9"/><stop offset="1" stop-color="#cfd8dc" stop-opacity=".7"/></linearGradient></defs>
<rect x="20" y="6" width="80" height="102" rx="12" fill="url(#capot)" stroke="#c4ced2"/>
<rect x="40" y="34" width="40" height="22" rx="5" fill="#1d1d1f"/><rect x="51" y="56" width="18" height="38" fill="#121213"/>
<rect x="30" y="94" width="60" height="18" rx="3" fill="#1a1a1b"/>
<rect x="20" y="108" width="80" height="304" rx="15" fill="url(#g)"/><rect x="20" y="108" width="80" height="304" rx="15" fill="url(#vol)"/>
<g fill="#2a2a2a" fill-opacity=".8" text-anchor="middle">
<text x="60" y="140" font-family="{serif}" font-size="9" letter-spacing="1">LUSH CLOUD</text>
<text x="60" y="190" font-family="{serif}" font-size="8.5" letter-spacing=".8">{ligne1}</text>
<text x="60" y="201" font-family="{serif}" font-size="8.5" letter-spacing=".8">{ligne2}</text>
<text x="60" y="214" font-family="Arial, sans-serif" font-size="4.2">Fluid hydrating body mist</text>
<text x="60" y="219.5" font-family="Arial, sans-serif" font-size="4.2">Brume corps hydratante</text>
<g font-family="Arial, sans-serif" font-size="3.6" fill-opacity=".65"><text x="60" y="262">Complexe PUREYOUTH™</text><text x="60" y="267">Hydrate &amp; régénère la peau</text>
<text x="60" y="272">Formulation Made in Italy</text></g>
<text x="60" y="396" font-family="Arial, sans-serif" font-size="4.5">200 ml ℮ 6.76 fl.oz.</text></g>
</svg>"""
BRUMES = {"sbm001": ("#86d9d0", "#f8c9a8", "TROPICAL", "BREEZE"), "sbm002": ("#fbbdd0", "#e4346e", "PACIFIC", "AURA"),
          "sbm003": ("#f7d65e", "#ec5a36", "GOLDEN", "HOUR"), "sbm004": ("#a3e3da", "#2f8be0", "SUMMER", "DREAM"),
          "sbm005": ("#f8d84c", "#ef6a9c", "BRAZILIAN", "SUNSET")}

NOIR = """<linearGradient id="noir" x1="0" x2="1"><stop offset="0" stop-color="#060606"/><stop offset=".3" stop-color="#2e2e31"/><stop offset=".6" stop-color="#121214"/><stop offset="1" stop-color="#040404"/></linearGradient>
<linearGradient id="boite" x1="0" x2="1"><stop offset="0" stop-color="#151516"/><stop offset=".45" stop-color="#262628"/><stop offset="1" stop-color="#0e0e0f"/></linearGradient>""" + OR

# Monogramme « CP » doré de la Cooperativa Profumieri.
def monogramme(x, y, taille, legende=False):
    m = f"""<g fill="url(#or)" font-family="{SERIF}" font-style="italic">
<text x="{x - taille * .18}" y="{y + taille * .32}" text-anchor="middle" font-size="{taille}">C</text>
<text x="{x + taille * .2}" y="{y + taille * .42}" text-anchor="middle" font-size="{taille * .9}">P</text></g>"""
    if legende:
        m += f"""<g fill="url(#or)" font-family="{SERIF}" font-size="{taille * .2}" letter-spacing="{taille * .03}" text-anchor="middle">
<text x="{x}" y="{y + taille * .95}">COOPERATIVA</text><text x="{x}" y="{y + taille * 1.2}">PROFUMIERI</text></g>"""
    return m

SPRAY = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 300 320" width="300" height="320">
<defs>{NOIR}</defs>
<rect x="168" y="8" width="118" height="304" rx="3" fill="url(#boite)"/><rect x="168" y="8" width="7" height="304" fill="#fff" opacity=".05"/>
{monogramme(227, 135, 52, legende=True)}
<path d="M40 150q0-22 22-28h62q22 6 22 28v150q0 12-12 12H52q-12 0-12-12z" fill="url(#noir)"/>
<rect x="52" y="150" width="9" height="150" rx="4" fill="#fff" opacity=".1"/>
<rect x="76" y="96" width="34" height="26" rx="3" fill="#151516"/>
<path d="M66 96V70q0-14 14-16h52l14 8-6 8h-26v26z" fill="#1c1c1e"/><path d="M146 62l22 4-4 8-18-4z" fill="#111"/>
<path d="M88 96c-2 14-8 26-18 34l-6-4c8-8 12-18 12-30z" fill="#141415"/>
{monogramme(93, 205, 30)}
<text x="93" y="238" text-anchor="middle" font-family="{SERIF}" font-size="6" letter-spacing="1.2" fill="url(#or)">SPRAY D'AMBIANCE</text>
</svg>"""

def diffuseur_flacon(cx, cy, r, cle):
    return f"""<g><rect x="{cx - r * .2}" y="{cy - r * 1.32}" width="{r * .4}" height="{r * .3}" rx="{r * .05}" fill="url(#liege)"/>
<rect x="{cx - r * .17}" y="{cy - r * 1.04}" width="{r * .34}" height="{r * .12}" fill="#d9c6a0" opacity=".8"/>
<rect x="{cx - r * .24}" y="{cy - r * 1.06}" width="{r * .48}" height="{r * .2}" rx="{r * .05}" fill="#eef0ee" stroke="#c9cec9" stroke-width=".8"/>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="url(#verre)"/>
<clipPath id="b{cle}"><circle cx="{cx}" cy="{cy}" r="{r}"/></clipPath>
<g clip-path="url(#b{cle})"><rect x="{cx - r}" y="{cy - r * .78}" width="{r * 2}" height="{r * 2}" fill="url(#huile)" opacity=".85"/>
<rect x="{cx - r}" y="{cy - r * .8}" width="{r * 2}" height="{r * .04}" fill="#fff" opacity=".6"/></g>
<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" stroke="#c9cec9" stroke-width="1.2"/>
<ellipse cx="{cx - r * .42}" cy="{cy - r * .38}" rx="{r * .16}" ry="{r * .34}" fill="#fff" opacity=".5" transform="rotate(30 {cx - r * .42} {cy - r * .38})"/>
<path d="{medaille(cx, cy + r * .05, r * .42)}" fill="url(#or)" stroke="#7a5521" stroke-width=".6"/>
<circle cx="{cx}" cy="{cy + r * .05}" r="{r * .27}" fill="#2a2016" opacity=".85"/>
{monogramme(cx, cy + r * .02, r * .3)}</g>"""

def medaille(cx, cy, r):
    # Médaille festonnée à 10 lobes, comme l'écusson doré des diffuseurs.
    import math
    pts = []
    for k in range(40):
        a = 2 * math.pi * k / 40
        rr = r * (1 + .1 * math.cos(10 * a))
        pts.append(f"{cx + rr * math.cos(a):.1f} {cy + rr * math.sin(a):.1f}")
    return "M" + " L".join(pts) + "Z"

def boite_diffuseur(x, y, w, h):
    return f"""<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="2" fill="url(#boite)"/><rect x="{x}" y="{y}" width="{w * .06}" height="{h}" fill="#fff" opacity=".05"/>
{monogramme(x + w / 2, y + h * .36, w * .36, legende=True)}"""

DIFFUSEUR = f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 560 260" width="560" height="260">
<defs>{NOIR}
<radialGradient id="verre" cx=".38" cy=".35" r=".75"><stop offset="0" stop-color="#fff"/><stop offset=".7" stop-color="#eef0ee"/><stop offset="1" stop-color="#cfd3cf"/></radialGradient>
<linearGradient id="huile" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#f6e7b8"/><stop offset="1" stop-color="#e2c27a"/></linearGradient>
<linearGradient id="liege" x1="0" x2="1"><stop offset="0" stop-color="#a9835a"/><stop offset=".5" stop-color="#d5b48a"/><stop offset="1" stop-color="#9d774f"/></linearGradient></defs>
{boite_diffuseur(78, 100, 70, 112)}{diffuseur_flacon(52, 214, 34, "p")}
{boite_diffuseur(258, 62, 92, 150)}{diffuseur_flacon(222, 200, 48, "m")}
{boite_diffuseur(456, 12, 102, 200)}{diffuseur_flacon(420, 186, 62, "g")}
</svg>"""

if __name__ == "__main__":
    fichiers = {"parfum-femme.svg": FEMME, "parfum-homme-mixte.svg": HOMME, "spray-ambiance.svg": SPRAY, "diffuseur.svg": DIFFUSEUR}
    fichiers.update({f"brume-{k}.svg": BRUME.format(haut=h, bas=b, ligne1=l1, ligne2=l2, serif=SERIF) for k, (h, b, l1, l2) in BRUMES.items()})
    for nom, svg in fichiers.items():
        with open("assets/img/" + nom, "w", encoding="utf-8") as f:
            f.write(svg)
    print(len(fichiers), "dessins écrits dans assets/img/")
