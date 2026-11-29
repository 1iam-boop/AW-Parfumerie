# AW Parfumerie

Site vitrine (sans paiement, panier de simulation uniquement) : recherche directe par nom ou inspiration, liste des parfums (femme, homme, mixte, luxe, luxury, créations, enfants), étuis, et soins corps, visage, rasage, cheveux, solaire, remèdes, animaux.

- `index.html` : la vitrine
- `assets/js/config.js` : **les informations à compléter** (téléphone, WhatsApp, Instagram, livraison, paiement, histoire, avis, mentions légales). Tant qu'un champ est vide, le site affiche un encadré « À compléter ».
- `mentions-legales.html` : la page des mentions légales (remplie à partir de `config.js`)
- `assets/js/quiz.js` : le test « Découvre ton parfum » (10 questions, profil olfactif, conseils expliqués)
- `assets/js/profils.js` : familles, facettes et notes de chaque parfum, **généré** depuis le classeur Excel avec `python3 outils/importer_catalogue.py AW_Parfumerie_Catalogue_Familles_Olfactives.xlsx` (ne pas ajouter le classeur au dépôt : il contient les modèles de devis et de factures)
- `assets/js/parfums.js` : **la liste des parfums** (une ligne = référence + nom ; prix à la fin pour Luxe et Luxury)
- `assets/js/produits.js` : **la liste des soins** (source : AW Catalogue) ; mettre `AFFICHER_PRIX = false` pour masquer tous les prix
- `assets/css/vitrine.css` : le style (crème, prune, taupe, brun)
- `assets/img/` : dessins vectoriels des produits (SVG, nets à toutes les tailles), générés par `python3 outils/dessins_produits.py`

## Mise en ligne sur GitHub Pages
Settings → Pages → Source : « Deploy from a branch » → branche `main`, dossier `/ (root)`.
Le site sera disponible sur `https://<utilisateur>.github.io/Nextface/`.
