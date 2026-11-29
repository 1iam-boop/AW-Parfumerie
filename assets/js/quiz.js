/*
 * « Découvre ton parfum » : test en 10 questions.
 *
 * Chaque parfum reçoit un profil à partir de ses notes, de ses facettes et de sa famille
 * (données du classeur, voir assets/js/profils.js). Chaque réponse ajoute ou retire du poids
 * à des familles de notes ; le parfum dont le profil colle le mieux aux réponses arrive en tête.
 */
(function () {
  const AW = window.AW;
  const $ = (s) => document.querySelector(s);
  const echapper = AW.echapper, euros = AW.euros;
  const sansAccent = (t) => t.normalize("NFD").replace(/[̀-ͯ]/g, "").toLowerCase();

  // ——— 1. Profil de chaque parfum ———
  // Familles de notes utilisées par le test, avec la façon d'en parler au client.
  const TAGS = {
    fleurs: "les fleurs", rose: "la rose", blanches: "les fleurs blanches", poudre: "les notes poudrées",
    fruits: "les notes fruitées", agrumes: "les agrumes", marin: "les notes marines", aromatique: "les herbes aromatiques",
    gourmand: "les notes gourmandes", cafe: "le café et le cacao", vanille: "la vanille", epices: "les épices",
    bois: "les bois", fume: "l'encens, l'oud et le tabac", cuir: "le cuir", ambre: "l'ambre", musc: "le musc"
  };
  // Mots-clés (sans accents) qui rattachent une note ou une facette à une famille de notes.
  const MOTS = [
    [/^rose( blanche| de mai)?$|rosee/, ["rose", "fleurs"]],
    [/jasmin|tubereuse|fleur d'oranger|gardenia|ylang|muguet|magnolia|\blys\b|fleurs blanches|narcisse|osmanthus|tiare|amaryllis|nenuphar|solaire/, ["blanches", "fleurs"]],
    [/neroli/, ["blanches", "agrumes"]],
    [/iris|violette|heliotrope|poudr|aldehyd|lilas|glycine|aubepine/, ["poudre", "fleurs"]],
    [/pivoine|freesia|orchidee|lotus|chevrefeuille|cyclamen|florale|bouquet|^fleurs$|olivier/, ["fleurs"]],
    [/geranium/, ["fleurs", "aromatique"]],
    [/poire|peche|framboise|cassis|fraise|cerise|prune|pomme|abricot|ananas|litchi|fruit|melon|papaye|tamarin|fruitee?/, ["fruits"]],
    [/citron|bergamote|mandarine|\borange\b|pamplemousse|cedrat|hesperid|agrume/, ["agrumes"]],
    [/notes? marines?|sel marin|algues|aquatique|calone|^salee/, ["marin"]],
    [/lavande|menthe|sauge|romarin|basilic|thym|estragon|genevrier|laurier|myrte|sapin|foin|galbanum|\bthe\b|the vert|the noir|figuier|carvi|aromatique|fougere|verte|fraiche/, ["aromatique"]],
    [/vanill/, ["vanille", "gourmand"]],
    [/tonka/, ["vanille", "gourmand"]],
    [/cafe|cacao|chocolat/, ["cafe", "gourmand"]],
    [/caramel|pralin|miel|amande|lait|lactee|panna cotta|panettone|sucre|noix de coco|rhum|cognac|liqueur|orge|fruits secs|pistache|gourmand|boozy|confit/, ["gourmand"]],
    [/cannelle|girofle|cardamome|poivre|gingembre|safran|muscade|cumin|piment|epic|coriandre|sichuan/, ["epices"]],
    [/cedre|santal|vetiver|\bbois\b|boisee?|patchouli|gaiac|cypres|ebene|mousse de chene|^mousse$|silex|minerale|chypr/, ["bois"]],
    [/encens|oud|myrrhe|tabac|resine|labdanum|benjoin|cannabis|bouleau|opoponax|tolu|fumee|daim/, ["fume"]],
    [/cuir|daim/, ["cuir"]],
    [/ambre|ambroxan|ambree|orientale|cire d'abeille/, ["ambre"]],
    [/musc|ambrette/, ["musc"]],
    [/davana|maninka/, ["fruits"]],
    [/truffe/, ["bois"]]
  ];
  const BONUS_FAMILLE = {
    "Florale": { fleurs: 2 }, "Orientale / Ambrée": { ambre: 2, epices: 1 }, "Boisée": { bois: 2 },
    "Gourmande": { gourmand: 2 }, "Aromatique / Fougère": { aromatique: 2 }, "Aquatique / Marine": { marin: 2 },
    "Chyprée": { bois: 1, fleurs: 0.5, agrumes: 0.5 }, "Fruitée": { fruits: 2 }, "Hespéridée (agrumes)": { agrumes: 2 }, "Cuirée": { cuir: 2 }
  };
  const tagsDe = (texte) => {
    const t = sansAccent(texte.trim());
    const res = new Set();
    MOTS.forEach(([re, tags]) => { if (re.test(t)) tags.forEach((x) => res.add(x)); });
    if (/poivre rose|pamplemousse rose|bois de rose/.test(t)) res.delete("rose");
    return [...res];
  };

  const CANDIDATS = PARFUMS.map((p, i) => ({ p, i })).filter(({ p }) => p.gamme !== "enfant" && p.familleOlf);
  CANDIDATS.forEach((c) => {
    const brut = {}, notesParTag = {};
    const ajoute = (tag, poids, note) => {
      brut[tag] = (brut[tag] || 0) + poids;
      if (note) (notesParTag[tag] = notesParTag[tag] || []).push(note);
    };
    (c.p.notesPrincipales || []).forEach((n) => tagsDe(n).forEach((t) => ajoute(t, 1, n)));
    (c.p.facettes || "").split(",").forEach((f) => f.trim() && tagsDe(f).forEach((t) => ajoute(t, 1)));
    Object.entries(BONUS_FAMILLE[c.p.familleOlf] || {}).forEach(([t, w]) => ajoute(t, w));
    c.v = {};
    Object.keys(TAGS).forEach((t) => { c.v[t] = 1 - Math.exp(-(brut[t] || 0) / 1.5); });
    c.notesParTag = notesParTag;
    // Intensité estimée : notes chaudes et denses contre notes fraîches et légères.
    const lourd = ["ambre", "fume", "cuir", "gourmand", "epices", "vanille", "cafe"].reduce((s, t) => s + c.v[t], 0);
    const leger = ["agrumes", "marin", "aromatique", "fruits"].reduce((s, t) => s + c.v[t], 0);
    let int = 0.5 + (lourd - leger) / 5;
    if (c.p.gamme === "luxury") int += 0.1;
    if (/puissante/i.test(c.p.facettes || "")) int += 0.2;
    c.int = Math.max(0, Math.min(1, int));
  });

  // ——— 2. Les 10 questions ———
  // poids : familles de notes renforcées (positif) ou évitées (négatif). int : sillage visé (0 discret, 1 intense).
  const QUESTIONS = [
    { titre: "Pour qui est ce parfum ?", aide: "On commence simple. Tu pourras toujours explorer les autres parfums ensuite.",
      choix: [
        { t: "Pour moi", d: "Plutôt féminin", genre: "Femme" },
        { t: "Pour moi", d: "Plutôt masculin", genre: "Homme" },
        { t: "Un cadeau pour elle", genre: "Femme", cadeau: true },
        { t: "Un cadeau pour lui", genre: "Homme", cadeau: true },
        { t: "Peu importe", d: "J'aime aussi les parfums mixtes", genre: "" }
      ] },
    { titre: "Quand le porteras-tu le plus souvent ?", aide: "Un parfum de tous les jours et un parfum de soirée ne racontent pas la même histoire.",
      choix: [
        { t: "Au quotidien", d: "Au travail, en cours, partout", poids: { musc: 0.8, agrumes: 0.6, fleurs: 0.4, aromatique: 0.5 }, int: 0.35 },
        { t: "En soirée", d: "Pour sortir et se faire remarquer", poids: { ambre: 0.8, gourmand: 0.6, epices: 0.5, fume: 0.4 }, int: 0.75 },
        { t: "Le week-end", d: "En mode détente", poids: { fruits: 0.6, musc: 0.5, agrumes: 0.4, vanille: 0.3 }, int: 0.45 },
        { t: "Pour les grandes occasions", d: "Mariage, rendez-vous, fête", poids: { ambre: 0.6, fume: 0.5, fleurs: 0.4, bois: 0.4 }, int: 0.7 }
      ] },
    { titre: "Quelle saison te ressemble le plus ?", aide: "Ta saison préférée en dit long sur les notes qui te font du bien.",
      choix: [
        { t: "Le printemps", d: "Fleurs, lumière, renouveau", poids: { fleurs: 1, fruits: 0.6, rose: 0.4 } },
        { t: "L'été", d: "Soleil, mer, légèreté", poids: { agrumes: 1, marin: 0.9, aromatique: 0.4, fruits: 0.3 } },
        { t: "L'automne", d: "Balades en forêt, feuilles mortes", poids: { bois: 1, epices: 0.7, cuir: 0.4, fume: 0.4 } },
        { t: "L'hiver", d: "Plaid, chocolat chaud, cocooning", poids: { vanille: 0.9, gourmand: 0.8, ambre: 0.7 } }
      ] },
    { titre: "Le dessert qui te fait craquer ?", aide: "Les goûts et les odeurs sont très liés : ta gourmandise nous guide.",
      choix: [
        { t: "Une salade de fruits frais", poids: { fruits: 1, agrumes: 0.4 } },
        { t: "Une crème brûlée ou un caramel", poids: { vanille: 1, gourmand: 1 } },
        { t: "Un fondant au chocolat ou un café", poids: { cafe: 1.2, gourmand: 0.7 } },
        { t: "Un sorbet citron", poids: { agrumes: 1, aromatique: 0.3 } },
        { t: "Pas trop de sucre pour moi", poids: { gourmand: -1, vanille: -0.5, bois: 0.3, aromatique: 0.3 } }
      ] },
    { titre: "Chez le fleuriste, tu repars avec…", aide: "Même si tu n'aimes pas les parfums fleuris, réponds avec ton instinct.",
      choix: [
        { t: "Des roses", poids: { rose: 1.2, fleurs: 0.6 } },
        { t: "Du jasmin ou de la fleur d'oranger", poids: { blanches: 1.2, fleurs: 0.6 } },
        { t: "Des iris et des violettes", d: "Un parfum doux et poudré", poids: { poudre: 1.2, fleurs: 0.4 } },
        { t: "Des pivoines et des freesias", d: "Frais et pétillant", poids: { fleurs: 0.8, fruits: 0.5 } },
        { t: "Plutôt une plante verte", d: "Les fleurs, ce n'est pas mon truc", poids: { fleurs: -1, aromatique: 0.8, bois: 0.3 } }
      ] },
    { titre: "L'endroit où tu te sens le mieux ?", aide: "Ferme les yeux une seconde et choisis celui qui t'apaise.",
      choix: [
        { t: "Sur une plage, face à la mer", poids: { marin: 1.2, agrumes: 0.5 } },
        { t: "Dans une forêt après la pluie", poids: { bois: 1.1, aromatique: 0.6 } },
        { t: "Dans un souk, entre épices et encens", poids: { epices: 1, fume: 1, ambre: 0.5 } },
        { t: "Dans une pâtisserie", poids: { gourmand: 1, vanille: 0.6, poudre: 0.3 } },
        { t: "Dans un jardin en fleurs", poids: { fleurs: 1, fruits: 0.4, blanches: 0.3 } }
      ] },
    { titre: "La matière que tu préfères porter ?", aide: "Un parfum, c'est un peu un vêtement invisible.",
      choix: [
        { t: "Un pull en cachemire tout doux", poids: { musc: 1, ambre: 0.5, poudre: 0.4, vanille: 0.3 } },
        { t: "Une veste en cuir", poids: { cuir: 1.2, fume: 0.5, bois: 0.3 } },
        { t: "Une chemise en lin bien fraîche", poids: { agrumes: 0.7, aromatique: 0.6, musc: 0.4, marin: 0.3 } },
        { t: "De la soie", poids: { fleurs: 0.6, blanches: 0.5, ambre: 0.4 } },
        { t: "Un jean et un t-shirt blanc", d: "Simple et efficace", poids: { musc: 0.6, fruits: 0.4, agrumes: 0.4 } }
      ] },
    { titre: "Quel sillage veux-tu laisser ?", aide: "Le sillage, c'est la trace que ton parfum laisse derrière toi.",
      choix: [
        { t: "Discret", d: "On le sent seulement en s'approchant", int: 0.2 },
        { t: "Présent mais élégant", d: "On le remarque sans qu'il s'impose", int: 0.5 },
        { t: "Inoubliable", d: "On me demande ce que je porte", int: 0.85 }
      ] },
    { titre: "Y a-t-il des notes que tu n'aimes pas ?", aide: "Tu peux en choisir plusieurs. On les évitera dans nos conseils.", multi: true,
      choix: [
        { t: "Les notes trop sucrées", poids: { gourmand: -1.5, vanille: -1, cafe: -0.8 } },
        { t: "Les fleurs trop présentes", poids: { fleurs: -1.5, blanches: -0.8, rose: -0.8 } },
        { t: "Les épices et l'encens", poids: { epices: -1.2, fume: -1.2 } },
        { t: "Le cuir et le tabac", poids: { cuir: -1.5, fume: -0.8 } },
        { t: "Les notes marines", poids: { marin: -1.5 } },
        { t: "Non, j'aime tout", aucun: true }
      ] },
    { titre: "Un parfum que tu aimes déjà ?", aide: "Facultatif, mais très utile : tape son nom ou sa marque, on te dira lequel lui ressemble chez nous.", libre: true }
  ];

  // ——— 3. Profils de client ———
  const PROFILS_CLIENT = [
    { nom: "Âme romantique", tags: ["fleurs", "rose", "blanches", "poudre"], texte: "Tu aimes les fleurs et la douceur. Les parfums floraux, poudrés ou aux fleurs blanches te ressemblent : élégants, lumineux, faciles à aimer." },
    { nom: "Âme pétillante", tags: ["fruits"], texte: "Tu aimes ce qui est vivant et joyeux. Les notes fruitées comme la poire, la pêche ou le cassis donnent à tes parfums de l'énergie et de la bonne humeur." },
    { nom: "Âme gourmande", tags: ["gourmand", "vanille", "cafe"], texte: "Vanille, caramel, café : tu aimes les parfums réconfortants qui donnent envie de s'approcher. Ils laissent un sillage chaleureux et addictif." },
    { nom: "Âme envoûtante", tags: ["ambre", "epices"], texte: "Tu aimes les parfums qui ont du caractère : l'ambre, les épices et les résines créent un sillage chaud, sensuel et mémorable." },
    { nom: "Âme mystérieuse", tags: ["fume", "cuir"], texte: "Oud, encens, cuir, tabac : tu préfères les parfums profonds et singuliers, ceux qu'on ne croise pas à chaque coin de rue." },
    { nom: "Élégance naturelle", tags: ["bois", "musc"], texte: "Bois nobles et muscs doux : tu aimes les parfums raffinés et sobres, qui se portent comme une seconde peau." },
    { nom: "Esprit libre", tags: ["agrumes", "marin", "aromatique"], texte: "Agrumes, air marin, herbes aromatiques : tu aimes les parfums frais et lumineux, qui donnent une sensation de liberté." }
  ];

  // ——— 4. Calcul ———
  let rep = [], etape = 0, budget = "";
  const choixDe = (k) => QUESTIONS[k].choix ? [].concat(rep[k] ?? []).map((j) => QUESTIONS[k].choix[j]) : [];

  function preferences() {
    const pref = {}, ints = [];
    for (let k = 0; k < 9; k++) choixDe(k).forEach((c) => {
      Object.entries(c.poids || {}).forEach(([t, w]) => { pref[t] = (pref[t] || 0) + w; });
      if (c.int != null) ints.push(c.int);
    });
    const genre = (choixDe(0)[0] || {}).genre || "";
    const cadeau = !!(choixDe(0)[0] || {}).cadeau;
    const intVisee = ints.length ? ints.reduce((a, b) => a + b) / ints.length : 0.5;
    const aime = rep[9] != null ? CANDIDATS.find((c) => c.i === rep[9]) : null;
    return { pref, genre, cadeau, intVisee, aime };
  }
  const similarite = (a, b) => {
    let ab = 0, aa = 0, bb = 0;
    Object.keys(TAGS).forEach((t) => { ab += a.v[t] * b.v[t]; aa += a.v[t] ** 2; bb += b.v[t] ** 2; });
    return aa && bb ? ab / Math.sqrt(aa * bb) : 0;
  };

  function classer(pr) {
    return CANDIDATS.map((c) => {
      let s = 0;
      Object.entries(pr.pref).forEach(([t, w]) => { s += w * c.v[t]; });
      s += 1.2 * (1 - Math.abs(pr.intVisee - c.int) * 2);
      if (pr.genre) s += c.p.genre === pr.genre ? 1.2 : c.p.genre === "Mixte" ? 0.6 : -99;
      else if (c.p.genre === "Mixte") s += 0.4;
      if (pr.aime) s += c.i === pr.aime.i ? 4 : 2.5 * similarite(c, pr.aime);
      return { c, s };
    }).filter((x) => x.s > -50).sort((a, b) => b.s - a.s);
  }

  function raisons(c, pr) {
    const lignes = [];
    if (pr.aime && pr.aime.i === c.i) lignes.push("C'est notre équivalent de " + echapper(c.p.inspiration.split(" · ")[0]) + ", le parfum que tu aimes déjà.");
    else if (pr.aime && similarite(c, pr.aime) > 0.8) lignes.push("Il est proche de " + echapper(pr.aime.p.nom) + ", notre équivalent du parfum que tu aimes.");
    Object.keys(TAGS)
      .map((t) => [t, (pr.pref[t] || 0) * c.v[t]])
      .filter(([t, x]) => x > 0.25 && (c.notesParTag[t] || []).length)
      .sort((a, b) => b[1] - a[1]).slice(0, 2)
      .forEach(([t]) => lignes.push("Tu aimes " + TAGS[t] + " : on y trouve " + [...new Set(c.notesParTag[t])].slice(0, 3).join(", ") + "."));
    const sillage = c.int < 0.35 ? "léger et discret" : c.int < 0.65 ? "présent mais élégant" : "intense et remarqué";
    lignes.push("Son sillage est " + sillage + (Math.abs(c.int - pr.intVisee) < 0.25 ? ", comme tu le souhaites." : "."));
    return lignes.slice(0, 3);
  }

  function profilClient(pr) {
    const scores = PROFILS_CLIENT.map((g) => ({ g, s: g.tags.reduce((a, t) => a + Math.max(0, pr.pref[t] || 0), 0) }));
    const total = scores.reduce((a, x) => a + x.s, 0) || 1;
    scores.sort((a, b) => b.s - a.s);
    return { principal: scores[0].g, barres: scores.filter((x) => x.s > 0).slice(0, 4).map((x) => ({ nom: x.g.nom, pct: Math.round((100 * x.s) / total) })) };
  }

  // ——— 5. Affichage ———
  const app = $("#quizApp"), intro = $("#quizIntro");
  const couleurFamille = (f) => (FAMILLES_OLFACTIVES[f] || {}).couleur || "#d8c3b5";

  function montrerEtape() {
    const q = QUESTIONS[etape];
    const pct = Math.round((etape / QUESTIONS.length) * 100);
    let corps;
    if (q.libre) {
      const deja = rep[9] != null ? PARFUMS[rep[9]] : null;
      corps = '<div class="quiz-free"><input type="search" id="quizLike" placeholder="Ex. La Vie est Belle, Sauvage, Baccarat…" autocomplete="off" aria-label="Un parfum que tu aimes" value="' +
        (deja ? echapper(deja.inspiration.split(" · ")[0]) : "") + '" /><ul class="quiz-sugg" id="quizSugg"></ul></div>' +
        '<div class="quiz-nav-end"><button class="btn btn-line" data-passer>Je n\'en ai pas</button>' +
        '<button class="btn btn-plum" data-voir ' + (deja ? "" : "hidden") + '>Voir mes résultats</button></div>';
    } else {
      const choisis = [].concat(rep[etape] ?? []);
      corps = '<div class="quiz-choices' + (q.choix.length > 4 ? " many" : "") + '">' + q.choix.map((c, j) =>
        '<button class="quiz-choice' + (choisis.includes(j) ? " on" : "") + '" data-j="' + j + '" aria-pressed="' + choisis.includes(j) + '">' +
        '<span class="qc-mark" aria-hidden="true"></span><span class="qc-text"><strong>' + echapper(c.t) + '</strong>' + (c.d ? '<span>' + echapper(c.d) + '</span>' : '') + '</span></button>').join("") + '</div>' +
        (q.multi ? '<div class="quiz-nav-end"><button class="btn btn-plum" data-suivant ' + (choisis.length ? "" : "disabled") + '>Continuer</button></div>' : '');
    }
    app.innerHTML = '<div class="quiz-card">' +
      '<div class="quiz-top"><button class="link-btn" data-retour>' + (etape ? "← Retour" : "← Accueil du test") + '</button><span>Question ' + (etape + 1) + ' sur ' + QUESTIONS.length + '</span></div>' +
      '<div class="quiz-bar"><span style="width:' + Math.max(pct, 4) + '%"></span></div>' +
      '<h2 class="quiz-q" tabindex="-1">' + q.titre + '</h2><p class="quiz-help">' + q.aide + '</p>' + corps + '</div>';
    app.querySelector(".quiz-q").focus({ preventScroll: true });
    if (q.libre) brancherRecherche();
  }

  function brancherRecherche() {
    const input = $("#quizLike"), sugg = $("#quizSugg");
    const liste = CANDIDATS.filter((c) => c.p.inspiration);
    const chercher = () => {
      const q = sansAccent(input.value.trim());
      if (q.length < 2) { sugg.innerHTML = ""; return; }
      const rang = (c) => { const n = sansAccent(c.p.inspiration.split(" · ")[0]); return n === q ? 0 : n.startsWith(q) ? 1 : 2; };
      const res = liste.filter((c) => sansAccent(c.p.inspiration + " " + c.p.nom).includes(q)).sort((a, b) => rang(a) - rang(b)).slice(0, 6);
      sugg.innerHTML = res.length ? res.map((c) => '<li><button data-aime="' + c.i + '"><strong>' + echapper(c.p.inspiration.replace(" · ", " — ")) + '</strong><span>Chez nous : ' + echapper(c.p.nom) + '</span></button></li>').join("")
        : '<li class="quiz-sugg-empty">On ne le trouve pas dans notre liste. Ce n\'est pas grave : clique sur « Je n\'en ai pas ».</li>';
    };
    input.addEventListener("input", chercher);
    if (!input.value) input.focus();
  }

  function montrerResultats() {
    const pr = preferences();
    const tous = classer(pr);
    const liste = budget ? tous.filter((x) => x.c.p.gamme === budget) : tous;
    const top = liste.slice(0, 5);
    const sMax = tous[0].s, sMin = tous[Math.min(tous.length - 1, 40)].s;
    const compat = (s) => Math.max(60, Math.min(97, Math.round(62 + (35 * (s - sMin)) / ((sMax - sMin) || 1))));
    const prof = profilClient(pr);
    const prixDes = (p) => p.prix15 ? "dès " + euros(p.prix15) + " en 15 ml" : euros(p.prixGrand) + " les " + p.grand;
    const notesPuces = (p, n) => (p.notesPrincipales || []).slice(0, n).map((x) => '<span class="chip-note">' + echapper(x) + '</span>').join("");
    const budgets = [["", "Tous les budgets"], ["classique", "35 € les 70 ml"], ["luxe", "Luxe"], ["luxury", "Luxury"], ["creation", "Créations"]];

    let html = '<div class="quiz-result">' +
      '<div class="res-profile"><p class="res-eyebrow">Ton profil olfactif</p><h2 class="res-persona">' + prof.principal.nom + '</h2><p>' + prof.principal.texte + '</p>' +
      '<ul class="res-bars">' + prof.barres.map((b) => '<li><span>' + b.nom + '</span><span class="bar"><i style="width:' + b.pct + '%"></i></span><b>' + b.pct + ' %</b></li>').join("") + '</ul>' +
      (pr.cadeau ? '<p class="res-tip">Pour un cadeau, notre conseil : offre le 15 ml avec un étui. C\'est le format idéal pour faire découvrir un parfum.</p>' : '') + '</div>';
    html += '<div class="res-filter" role="group" aria-label="Budget">' + budgets.map(([v, t]) => '<button class="chip' + (budget === v ? " active" : "") + '" data-budget="' + v + '">' + t + '</button>').join("") + '</div>';

    if (!top.length) {
      html += '<p class="res-empty">Aucun parfum de cette gamme ne correspond à tes réponses. Essaie un autre budget.</p>';
    } else {
      const m = top[0].c, p = m.p;
      html += '<article class="res-main"><div class="res-photo" style="--c:' + couleurFamille(p.familleOlf) + '">' + AW.photo(p, "flacon", couleurFamille(p.familleOlf)) + '</div>' +
        '<div class="res-info"><p class="res-eyebrow">Notre conseil pour toi</p><h3>' + echapper(p.nom) + '</h3>' +
        '<p class="res-meta"><span class="res-compat">' + compat(top[0].s) + ' % compatible</span>' + echapper(p.familleOlf) + (p.facettes ? ' · ' + echapper(p.facettes) : '') + '</p>' +
        (p.inspiration ? '<p class="res-insp">Inspiré de ' + echapper(p.inspiration.replace(" · ", " — ")) + '</p>' : '') +
        '<ul class="res-why">' + raisons(m, pr).map((r) => '<li>' + r + '</li>').join("") + '</ul>' +
        '<div class="res-notes">' + notesPuces(p, 8) + '</div>' +
        '<div class="add-row">' + (p.ref15 ? '<button class="btn btn-plum btn-add" data-ajout="p:' + m.i + ':15 ml">Essayer en 15 ml · ' + euros(p.prix15) + '</button>' : '') +
        '<button class="btn ' + (p.ref15 ? "btn-line" : "btn-plum") + ' btn-add" data-ajout="p:' + m.i + ':' + p.grand + '">' + p.grand + ' · ' + euros(p.prixGrand) + '</button>' +
        '<button class="link-btn" data-fiche="' + m.i + '">Voir la fiche</button></div></div></article>';
      if (top.length > 1) html += '<h3 class="res-also">Tu pourrais aussi aimer</h3><div class="res-grid">' + top.slice(1).map((x) =>
        '<button class="res-card" data-fiche="' + x.c.i + '"><span class="res-dot" style="--c:' + couleurFamille(x.c.p.familleOlf) + '"></span>' +
        '<span class="res-compat small">' + compat(x.s) + ' %</span><strong>' + echapper(x.c.p.nom) + '</strong>' +
        '<span class="res-fam">' + echapper(x.c.p.familleOlf) + '</span><span class="res-notes">' + notesPuces(x.c.p, 3) + '</span>' +
        '<span class="res-price">' + prixDes(x.c.p) + '</span></button>').join("") + '</div>';
    }
    const resume = "Mon profil : " + prof.principal.nom + "\nMes conseils : " + top.map((x) => x.c.p.nom + " (" + x.c.p.ref + ")").join(", ");
    html += '<div class="res-actions"><p>Tu préfères un avis humain ? Envoie-nous ton résultat, on te répond personnellement.</p>' +
      '<a class="btn btn-plum" href="mailto:' + CONFIG.emails.join(",") + '?subject=' + encodeURIComponent("Mon résultat « Découvre ton parfum »") + '&body=' + encodeURIComponent("Bonjour,\n\n" + resume + "\n\nPouvez-vous me conseiller ?\n\nMerci !") + '">Demander un conseil</a>' +
      '<button class="btn btn-line" data-recommencer>Refaire le test</button></div></div>';
    app.innerHTML = html;
  }

  // ——— 6. Navigation ———
  function demarrer() {
    rep = []; etape = 0; budget = "";
    intro.hidden = true; app.hidden = false;
    montrerEtape();
    $("#decouvrir").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  function suivant() {
    if (etape < QUESTIONS.length - 1) { etape++; montrerEtape(); }
    else montrerResultats();
    $("#decouvrir").scrollIntoView({ behavior: "smooth", block: "start" });
  }
  document.querySelectorAll("[data-quiz]").forEach((b) => b.addEventListener("click", (e) => { e.preventDefault(); demarrer(); }));

  app.addEventListener("click", (e) => {
    const t = e.target;
    const choix = t.closest(".quiz-choice");
    if (choix) {
      const q = QUESTIONS[etape], j = +choix.dataset.j;
      if (q.multi) {
        let l = [].concat(rep[etape] ?? []);
        if (q.choix[j].aucun) l = [j];
        else { l = l.filter((x) => !q.choix[x].aucun); l = l.includes(j) ? l.filter((x) => x !== j) : l.concat(j); }
        rep[etape] = l; montrerEtape();
      } else {
        rep[etape] = j;
        choix.classList.add("on");
        setTimeout(suivant, 220);
      }
      return;
    }
    if (t.closest("[data-suivant]")) return suivant();
    if (t.closest("[data-retour]")) {
      if (etape) { etape--; montrerEtape(); } else { app.hidden = true; intro.hidden = false; }
      return;
    }
    const aime = t.closest("[data-aime]");
    if (aime) { rep[9] = +aime.dataset.aime; return montrerResultats(); }
    if (t.closest("[data-passer]")) { rep[9] = null; return montrerResultats(); }
    if (t.closest("[data-voir]")) return montrerResultats();
    const b = t.closest("[data-budget]");
    if (b) { budget = b.dataset.budget; return montrerResultats(); }
    const f = t.closest("[data-fiche]");
    if (f) return AW.ouvrirParfum(+f.dataset.fiche);
    const a = t.closest("[data-ajout]");
    if (a) return AW.ajouter(a.dataset.ajout);
    if (t.closest("[data-recommencer]")) return demarrer();
  });
})();
