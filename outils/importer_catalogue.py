"""Génère assets/js/profils.js à partir du classeur « AW_Parfumerie_Catalogue_Familles_Olfactives.xlsx ».

Utilisation (depuis la racine du dépôt) :
    python3 outils/importer_catalogue.py chemin/vers/AW_Parfumerie_Catalogue_Familles_Olfactives.xlsx

Seuls la famille olfactive, les facettes, les notes principales et le genre de chaque parfum
sont repris (feuille « Catalogue »). Le classeur lui-même ne doit pas être ajouté au dépôt :
il contient aussi les modèles de devis et de factures.
"""
import json
import sys

import openpyxl

SORTIE = "assets/js/profils.js"


def main(chemin):
    feuille = openpyxl.load_workbook(chemin, data_only=True)["Catalogue"]
    lignes = list(feuille.iter_rows(values_only=True))
    entetes = lignes[0]
    profils = {}
    for valeurs in lignes[1:]:
        ligne = dict(zip(entetes, valeurs))
        ref, famille = ligne.get("Réf."), ligne.get("Famille olfactive")
        if not ref or famille in (None, "Enfant", "Accessoire"):
            continue
        notes = (ligne.get("Notes principales") or "").strip()
        if notes.startswith("profil indiqué") or notes.startswith("composition non"):
            notes = ""
        profils[str(ref)] = {
            "famille": famille,
            "facettes": (ligne.get("Facettes") or "").strip(),
            "notes": [n.strip() for n in notes.split(",") if n.strip()],
            "genre": ligne.get("Genre"),
        }
    with open(SORTIE, "w", encoding="utf-8") as f:
        f.write("// Fichier généré par outils/importer_catalogue.py — ne pas modifier à la main.\n")
        f.write("// Source : AW_Parfumerie_Catalogue_Familles_Olfactives.xlsx, feuille « Catalogue ».\n")
        f.write("const PROFILS = {\n")
        f.write(",\n".join("  " + json.dumps(ref, ensure_ascii=False) + ": " + json.dumps(p, ensure_ascii=False) for ref, p in profils.items()))
        f.write("\n};\n")
    print(f"{len(profils)} profils écrits dans {SORTIE}")


if __name__ == "__main__":
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    main(sys.argv[1])
