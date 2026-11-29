"""Génère les dessins vectoriels (SVG) des produits dans assets/img/, à l'image des visuels fournis.

Utilisation (depuis la racine du dépôt) : python3 outils/dessins_produits.py
Les SVG restent nets à toutes les tailles, contrairement aux photos issues de captures d'écran.
"""

SERIF = "Didot, 'Bodoni 72', 'Bodoni MT', 'Playfair Display', Georgia, 'Times New Roman', serif"

SANS = "'Helvetica Neue', Helvetica, Arial, sans-serif"

# Flacons Olfazeta : bouchon marbré (femme) ou écaille (homme/mixte), bague cuivrée, corps à pans coupés.
# Les matières sont générées par des textures de bruit SVG (feTurbulence).
def flacon(v):
    femme = v == "femme"
    # Géométrie (viewBox 260 x 560), mesurée sur la photo.
    cap = "M16 14 Q16 8 22 8 H238 Q244 8 244 14 L232 146 Q231 152 225 152 H35 Q29 152 28 146 Z"
    corps = "M6 214 Q6 198 22 198 H238 Q254 198 254 214 L227 540 Q226 552 214 552 H46 Q34 552 33 540 Z"
    pan_g = "M6 214 Q6 198 22 198 H38 L58 552 H46 Q34 552 33 540 Z"
    pan_d = "M222 198 H238 Q254 198 254 214 L227 540 Q226 552 214 552 H202 Z"
    if femme:
        corps_fill = """<linearGradient id="cf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#e9eaed"/><stop offset=".55" stop-color="#dfe0e5"/><stop offset="1" stop-color="#d3d4db"/></linearGradient>
<linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="#eeeff2"/><stop offset="1" stop-color="#f7f7f9"/></linearGradient>
<linearGradient id="pd" x1="0" x2="1"><stop offset="0" stop-color="#cbcbd2"/><stop offset="1" stop-color="#b9b9c2"/></linearGradient>"""
        texte_or = ("#c9a873", "#9c7a47")
        reflets = """<rect x="62" y="200" width="40" height="352" fill="#fff" opacity=".45" filter="url(#flou8)"/>
<rect x="160" y="200" width="40" height="352" fill="#9a9aa6" opacity=".10" filter="url(#flou8)"/>"""
        bord = "#cfcfd5"
    else:
        corps_fill = """<linearGradient id="cf" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#1c1c1f"/><stop offset=".5" stop-color="#101012"/><stop offset="1" stop-color="#060607"/></linearGradient>
<linearGradient id="pg" x1="0" x2="1"><stop offset="0" stop-color="#2a2a2e"/><stop offset=".5" stop-color="#4a4a50"/><stop offset="1" stop-color="#1d1d20"/></linearGradient>
<linearGradient id="pd" x1="0" x2="1"><stop offset="0" stop-color="#050506"/><stop offset="1" stop-color="#121214"/></linearGradient>"""
        texte_or = ("#e6c88d", "#b38a4a")
        reflets = """<rect x="26" y="204" width="22" height="344" fill="#fff" opacity=".10" filter="url(#flou8)"/>
<rect x="62" y="210" width="4" height="330" fill="#fff" opacity=".16" filter="url(#flou2)"/>
<rect x="160" y="204" width="50" height="344" fill="#fff" opacity=".05" filter="url(#flou8)"/>
<rect x="46" y="232" width="168" height="196" rx="10" fill="#fff" fill-opacity=".025" filter="url(#flou2)"/>"""
        bord = "#000"

    if femme:
        matiere = """<filter id="mat" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".011 .019" numOctaves="5" seed="11" result="n"/>
<feColorMatrix in="n" type="matrix" values="0 0 0 0 .86  0 0 0 0 .77  0 0 0 0 .77  2.6 0 0 0 -1.0" result="nuages0"/>
<feGaussianBlur in="nuages0" stdDeviation=".9" result="nuages"/>
<feTurbulence type="turbulence" baseFrequency=".008 .02" numOctaves="3" seed="4" result="t"/>
<feColorMatrix in="t" type="matrix" values="0 0 0 0 .80  0 0 0 0 .70  0 0 0 0 .71  -5 0 0 0 1" result="veines"/>
<feComponentTransfer in="veines" result="veines1"><feFuncA type="linear" slope=".5"/></feComponentTransfer>
<feGaussianBlur in="veines1" stdDeviation=".7" result="veines2"/>
<feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="nuages"/><feMergeNode in="veines2"/></feMerge></filter>
<linearGradient id="capBase" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#faf7f6"/><stop offset=".6" stop-color="#f3eceb"/><stop offset="1" stop-color="#ebe1df"/></linearGradient>"""
    else:
        matiere = """<filter id="mat" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
<feTurbulence type="fractalNoise" baseFrequency=".03 .05" numOctaves="4" seed="21" result="n"/>
<feColorMatrix in="n" type="matrix" values="1 0 0 0 0  1 0 0 0 0  1 0 0 0 0  0 0 0 0 1" result="g"/>
<feComponentTransfer in="g" result="c"><feFuncR type="table" tableValues=".04 .04 .045 .05 .08 .22 .44 .58"/>
<feFuncG type="table" tableValues=".025 .025 .028 .03 .042 .09 .19 .27"/><feFuncB type="table" tableValues=".02 .02 .02 .022 .025 .04 .07 .10"/></feComponentTransfer>
<feGaussianBlur in="c" stdDeviation=".9"/></filter>
<linearGradient id="capBase" x1="0" x2="1"><stop offset="0" stop-color="#2a1a12"/><stop offset="1" stop-color="#2a1a12"/></linearGradient>"""

    return f"""<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 260 560" width="260" height="560">
<defs>{corps_fill}{matiere}
<linearGradient id="cuivre" x1="0" x2="1"><stop offset="0" stop-color="#6d3a22"/><stop offset=".18" stop-color="#b7714d"/><stop offset=".38" stop-color="#f3c6a6"/>
<stop offset=".52" stop-color="#e1a07c"/><stop offset=".75" stop-color="#a65f3d"/><stop offset="1" stop-color="#5e301b"/></linearGradient>
<linearGradient id="cuivreV" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".4" stop-color="#fff" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".35"/></linearGradient>
<linearGradient id="or" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="{texte_or[0]}"/><stop offset="1" stop-color="{texte_or[1]}"/></linearGradient>
<linearGradient id="capOmbre" x1="0" y1="0" x2="0" y2="1"><stop offset="0" stop-color="#fff" stop-opacity=".35"/><stop offset=".12" stop-color="#fff" stop-opacity="0"/><stop offset=".8" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".22"/></linearGradient>
<linearGradient id="capCote" x1="0" x2="1"><stop offset="0" stop-color="#fff" stop-opacity=".3"/><stop offset=".08" stop-color="#fff" stop-opacity="0"/><stop offset=".9" stop-color="#000" stop-opacity="0"/><stop offset="1" stop-color="#000" stop-opacity=".25"/></linearGradient>
<filter id="grain" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3"/><feColorMatrix values="0 0 0 0 .45  0 0 0 0 .45  0 0 0 0 .5  0 0 0 .09 0"/></filter>
<filter id="flou2"><feGaussianBlur stdDeviation="2"/></filter><filter id="flou8"><feGaussianBlur stdDeviation="8"/></filter>
<clipPath id="clipCap"><path d="{cap}"/></clipPath><clipPath id="clipCorps"><path d="{corps}"/></clipPath>
</defs>
<ellipse cx="130" cy="553" rx="112" ry="6" fill="#000" opacity=".18" filter="url(#flou2)"/>
<!-- corps -->
<g clip-path="url(#clipCorps)">
<rect y="190" width="260" height="370" fill="url(#cf)"/>
<path d="{pan_g}" fill="url(#pg)"/><path d="{pan_d}" fill="url(#pd)"/>
<rect x="0" y="198" width="260" height="10" fill="#fff" opacity="{'.7' if femme else '.12'}"/>
{'<rect y="190" width="260" height="370" filter="url(#grain)"/>' if femme else '<rect y="216" width="260" height="40" fill="#fff" opacity=".04" filter="url(#flou8)"/>'}
<ellipse cx="130" cy="204" rx="70" ry="12" fill="#000" opacity="{'.12' if femme else '.4'}" filter="url(#flou8)"/>
{reflets}
</g>
<path d="{corps}" fill="none" stroke="{bord}" stroke-width="1"/>
<!-- étiquette -->
<g transform="translate(130 300)">
<g transform="translate(0 -4) scale(1.2)">
<clipPath id="logoClip"><rect x="-15" y="-31" width="30" height="30" rx="5"/></clipPath>
<rect x="-15" y="-31" width="30" height="30" rx="5" fill="url(#or)"/>
<g clip-path="url(#logoClip)" stroke="{'#6f5233' if femme else '#1a0f08'}" stroke-width="4.2" stroke-linecap="butt" opacity=".85">
<path d="M8 -31 L-22 -4"/><path d="M22 -28 L-8 -1"/></g>
<rect x="-15" y="-31" width="30" height="30" rx="5" fill="none" stroke="#fff" stroke-opacity=".25" stroke-width=".6"/></g>
<text y="30" text-anchor="middle" font-family="{SERIF}" font-size="31" fill="url(#or)" letter-spacing=".2">olfazeta</text>
<text y="48" text-anchor="middle" font-family="{SANS}" font-size="9" fill="url(#or)" letter-spacing=".4">Extrait De Parfum</text>
<text x="-44" y="76" text-anchor="middle" font-family="{SANS}" font-size="6" fill="url(#or)">70 mL ℮</text>
<text x="44" y="76" text-anchor="middle" font-family="{SANS}" font-size="6" fill="url(#or)">2.4 FL.OZ.</text></g>
<!-- bague cuivrée -->
<path d="M80 150 H180 Q185 150 185 155 V160 H75 V155 Q75 150 80 150 Z" fill="url(#cuivre)"/>
<rect x="80" y="160" width="100" height="27" fill="url(#cuivre)"/><rect x="80" y="160" width="100" height="27" fill="url(#cuivreV)"/>
<rect x="115" y="165" width="30" height="17" rx="1.5" fill="#3b1d10"/><rect x="117" y="167" width="26" height="5" fill="#fff" opacity=".12"/>
<path d="M84 187 H176 L172 198 H88 Z" fill="url(#cuivre)"/><path d="M84 187 H176 L172 198 H88 Z" fill="#000" opacity=".25"/>
<rect x="75" y="159" width="110" height="1.2" fill="#fff" opacity=".45"/>
<!-- bouchon -->
<g clip-path="url(#clipCap)">
<rect x="0" y="0" width="260" height="160" fill="url(#capBase)" filter="url(#mat)"/>
<rect x="0" y="0" width="260" height="160" fill="url(#capOmbre)"/><rect x="0" y="134" width="260" height="20" fill="{'#b9a9a7' if femme else '#000'}" opacity="{'.14' if femme else '.3'}"/><rect x="0" y="0" width="260" height="160" fill="url(#capCote)"/>
<path d="M40 8 L56 152 H72 L58 8 Z" fill="#fff" opacity="{'.35' if femme else '.12'}" filter="url(#flou2)"/>
<path d="M18 10 L30 150 H38 L28 10 Z" fill="#fff" opacity="{'.25' if femme else '.16'}" filter="url(#flou2)"/>
<path d="M232 10 L222 150 H228 L240 10 Z" fill="#fff" opacity="{'.10' if femme else '.10'}" filter="url(#flou2)"/>
</g>
<path d="{cap}" fill="none" stroke="{'#d9c9c6' if femme else '#120a06'}" stroke-width="1"/>
<path d="M22 10 H238" stroke="#fff" stroke-opacity="{'.9' if femme else '.25'}" stroke-width="1.5"/>
</svg>"""


OR = """<linearGradient id="or" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stop-color="#9a7434"/><stop offset=".45" stop-color="#f0d08a"/><stop offset="1" stop-color="#a87b33"/></linearGradient>"""

FEMME = flacon("femme")
HOMME = flacon("homme")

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
