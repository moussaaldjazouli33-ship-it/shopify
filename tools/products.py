# -*- coding: utf-8 -*-
"""Contenu des 4 produits : génère templates/product.<suffixe>.json et produits-shopify.csv.
Lancer depuis la racine du dépôt : python3 tools/products.py"""
import csv, json

LIVRAISON = "<p>Livraison dans les 58 wilayas en 2 à 5 jours ouvrés, à domicile ou au bureau (stop desk). Vous payez en espèces au livreur à la réception du colis. Un conseiller vous appelle avant l'expédition pour confirmer votre commande.</p>"

PRODUCTS = [
  {
    "suffix": "mousse-epilatoire",
    "handle": "mousse-epilatoire",
    "title": "Mousse Épilatoire Douce – Peau Lisse Sans Douleur",
    "type": "Épilation", "tags": "épilation, corps, best-seller",
    "variants": [("Default Title", 2900, 4500, "MOUSSE-01")],
    "option": "Title",
    "badge": "Best-seller · Épilation sans douleur",
    "seo": "Mousse épilatoire douce : retirez les poils en quelques minutes, sans rasoir ni douleur. Paiement à la livraison partout en Algérie.",
    "body": "<p>Fini le rasoir, les coupures et la cire qui fait mal. La <strong>Mousse Épilatoire Douce</strong> élimine les poils en quelques minutes et laisse la peau lisse et douce.</p><p>Sa texture mousse s'applique facilement et ne coule pas. Sa formule à l'aloe vera respecte la peau.</p><ul><li>Pour les jambes, les bras et les aisselles</li><li>Sans douleur, sans irritation de rasoir</li><li>Résultat plus durable que le rasage, sans poils coupés « piquants »</li></ul>",
    "benefits": "Épilation sans douleur ni rasoir\nAgit en 5 à 10 minutes seulement\nPeau lisse et douce, sans irritation de rasoir\nFormule enrichie à l'aloe vera\nJambes, bras et aisselles",
    "trust": [("leaf","Aloe vera"),("clock","5 à 10 min"),("heart","Sans douleur")],
    "usage": "<ol><li>Agitez le flacon et appliquez une couche épaisse de mousse sur une peau propre et sèche, sans frotter.</li><li>Laissez agir 5 à 10 minutes. Ne dépassez jamais 10 minutes.</li><li>Retirez la mousse avec la spatule, à rebrousse-poil, puis rincez abondamment à l'eau tiède.</li></ol>",
    "precautions": "<ul><li>Faites un test sur une petite zone 24h avant la première utilisation.</li><li>Ne pas utiliser sur le visage, les zones intimes, une peau irritée, blessée ou récemment rasée.</li><li>Évitez le soleil, le parfum et le déodorant dans les 24h suivant l'application.</li><li>Tenir hors de portée des enfants. Usage externe uniquement.</li></ul>",
    "steps": [("droplet","Appliquez","Une couche épaisse de mousse sur la zone à épiler, sans frotter."),("clock","Patientez","5 à 10 minutes, le temps que la formule agisse."),("sparkle","Retirez & rincez","Avec la spatule, puis à l'eau tiède : la peau est lisse.")],
    "split": ("Pourquoi elle va remplacer votre rasoir","<p>Le rasoir coupe le poil à la surface : il repousse vite et pique. La mousse agit plus en profondeur, pour une peau douce plus longtemps, sans coupure ni bouton de rasage.</p>",[("heart","Zéro douleur","Contrairement à la cire et à l'épilateur électrique."),("shield","Zéro coupure","Pas de lame, pas de risque de vous couper."),("leaf","Douce pour la peau","Formule à l'aloe vera, apaisante.")]),
    "faq": [("Est-ce que ça fait mal ?","<p>Non. La mousse agit sur le poil sans arrachage : l'épilation est indolore.</p>"),("Combien de temps dure le résultat ?","<p>Plus longtemps qu'un rasage, en général une à deux semaines selon la pilosité de chacun. Les poils repoussent plus doux qu'après un rasoir.</p>"),("Puis-je l'utiliser sur le visage ou le maillot ?","<p>Non. Elle est conçue pour les jambes, les bras et les aisselles uniquement.</p>"),("J'ai la peau sensible, est-ce adapté ?","<p>Faites toujours un test sur une petite zone 24h avant. S'il n'y a ni rougeur ni picotement, vous pouvez l'utiliser normalement.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis. Aucun paiement en ligne.</p>")],
    "reviews": [("Très efficace","Mes jambes sont toutes douces et sans douleur. Je ne reviens plus au rasoir.","Yasmine","Alger"),("Pratique et rapide","5 minutes sous la douche et c'est fini. Colis reçu en 3 jours, payé au livreur.","Nesrine","Blida"),("Bon produit","Aucune irritation sur mes aisselles alors que j'ai la peau sensible.","Meriem","Sétif")],
  },
  {
    "suffix": "bandes-blanchiment",
    "handle": "bandes-blanchiment-dentaire",
    "title": "Bandes de Blanchiment Dentaire – Sourire Éclatant",
    "type": "Soin dentaire", "tags": "dents, blanchiment, sourire, best-seller",
    "variants": [("Cure 7 jours (14 bandes)", 3500, 5500, "STRIPS-14"),("Cure 14 jours (28 bandes)", 5900, 9000, "STRIPS-28")],
    "option": "Cure",
    "badge": "Tendance · Sourire plus blanc à la maison",
    "seo": "Bandes de blanchiment dentaire : un sourire plus blanc à la maison, en 30 minutes par jour. Paiement à la livraison en Algérie.",
    "body": "<p>Retrouvez un sourire plus blanc sans aller chez le dentiste. Les <strong>Bandes de Blanchiment Dentaire</strong> atténuent les taches laissées par le café, le thé et la cigarette.</p><p>Elles adhèrent aux dents, ne glissent pas et se portent discrètement pendant 30 minutes : vous pouvez parler et vaquer à vos occupations.</p><ul><li>Bandes séparées pour le haut et le bas</li><li>Une application par jour</li><li>Effet visible progressivement au fil de la cure</li></ul>",
    "benefits": "Atténue les taches de café, thé et cigarette\n30 minutes par jour, à la maison\nAdhère bien, ne glisse pas\nBandes haut et bas, discrètes\nFormule douce pour l'émail",
    "trust": [("sparkle","Sourire éclatant"),("clock","30 min / jour"),("shield","Douce pour l'émail")],
    "usage": "<ol><li>Brossez-vous les dents, puis séchez-les légèrement avec un mouchoir.</li><li>Appliquez la bande du haut et celle du bas côté gel contre les dents, et pressez pour bien les faire adhérer.</li><li>Laissez poser 30 minutes, retirez les bandes et rincez-vous la bouche.</li><li>Une application par jour pendant toute la cure.</li></ol>",
    "precautions": "<ul><li>Réservé aux adultes. Déconseillé aux femmes enceintes ou allaitantes.</li><li>Ne pas utiliser en cas de caries, de gencives irritées ou d'appareil dentaire.</li><li>N'agit pas sur les couronnes, facettes et plombages.</li><li>En cas de sensibilité dentaire, espacez les applications ou arrêtez la cure.</li><li>Ne pas avaler. Tenir hors de portée des enfants.</li></ul>",
    "steps": [("sparkle","Brossez","Brossez et séchez légèrement vos dents."),("check-circle","Appliquez","Collez une bande en haut, une en bas, et pressez."),("clock","30 minutes","Retirez, rincez : c'est tout pour aujourd'hui.")],
    "split": ("Un sourire plus blanc, sans dentiste","<p>Le café, le thé et la cigarette ternissent l'émail jour après jour. Les bandes déposent un gel blanchissant directement au contact des dents, pour un sourire plus lumineux au fil de la cure.</p>",[("sparkle","Effet progressif","Votre sourire s'éclaircit jour après jour."),("clock","Seulement 30 min","Pendant que vous faites autre chose."),("heart","Plus de confiance","Souriez sur toutes vos photos.")]),
    "faq": [("Quand vais-je voir un résultat ?","<p>L'effet est progressif. Beaucoup de personnes voient une différence après quelques jours. Le résultat dépend de la teinte de départ et de la régularité.</p>"),("Est-ce que ça abîme les dents ?","<p>Utilisées comme indiqué (30 minutes, une fois par jour), les bandes sont conçues pour un usage à domicile. En cas de sensibilité, espacez les applications.</p>"),("Quelle cure choisir ?","<p>La cure de 7 jours convient pour un coup d'éclat. Pour des dents plus teintées (café, cigarette), choisissez la cure de 14 jours.</p>"),("Puis-je manger avec les bandes ?","<p>Non. Retirez-les avant de manger ou de boire autre chose que de l'eau.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Résultat visible","Mes dents sont plus blanches, je fume et ça a vraiment aidé. Je reprends la cure de 14 jours.","Karim","Oran"),("Facile à utiliser","Les bandes collent bien, je les mets le soir devant la télé.","Imane","Alger"),("Satisfaite","Livraison rapide au bureau de livraison, on m'a appelée pour confirmer. Produit conforme.","Sara","Annaba")],
  },
  {
    "suffix": "huile-romarin",
    "handle": "huile-romarin-cheveux",
    "title": "Huile de Romarin – Pousse & Force des Cheveux",
    "type": "Soin cheveux", "tags": "cheveux, romarin, pousse, naturel",
    "variants": [("Default Title", 2500, 3900, "ROMARIN-01")],
    "option": "Title",
    "badge": "Naturel · Le secret des cheveux longs",
    "seo": "Huile de romarin pour cheveux : nourrit le cuir chevelu et fortifie les cheveux. Paiement à la livraison partout en Algérie.",
    "body": "<p>Utilisée depuis des générations, l'huile de romarin est le rituel naturel préféré pour des cheveux plus forts et plus denses.</p><p>Appliquée en massage sur le cuir chevelu, elle le nourrit, stimule la circulation et fortifie les cheveux de la racine aux pointes.</p><ul><li>Fortifie les cheveux fragiles et réduit la casse</li><li>Nourrit le cuir chevelu</li><li>Flacon avec compte-gouttes, facile à doser</li></ul>",
    "benefits": "Fortifie les cheveux et réduit la casse\nStimule le cuir chevelu par le massage\nCheveux plus brillants et plus doux\nIngrédients d'origine naturelle\nCompte-gouttes précis, sans gaspillage",
    "trust": [("leaf","Origine naturelle"),("droplet","Compte-gouttes"),("heart","Tous types de cheveux")],
    "usage": "<ol><li>Appliquez quelques gouttes directement sur le cuir chevelu, raie par raie.</li><li>Massez du bout des doigts pendant 2 à 3 minutes.</li><li>Laissez poser au moins 1 heure, ou toute la nuit, puis faites votre shampoing.</li><li>Utilisez 2 à 3 fois par semaine. Les effets apparaissent avec une utilisation régulière sur plusieurs semaines.</li></ol>",
    "precautions": "<ul><li>Usage externe uniquement. Évitez le contact avec les yeux.</li><li>Faites un test dans le pli du coude 24h avant la première utilisation.</li><li>Femmes enceintes ou allaitantes : demandez l'avis d'un professionnel de santé.</li><li>En cas de chute de cheveux importante ou soudaine, consultez un médecin.</li></ul>",
    "steps": [("droplet","Quelques gouttes","Directement sur le cuir chevelu, raie par raie."),("heart","Massez","2 à 3 minutes pour stimuler le cuir chevelu."),("clock","Laissez agir","1 heure ou toute la nuit, puis shampoing.")],
    "split": ("Le rituel naturel pour des cheveux plus forts","<p>Le romarin est utilisé depuis toujours pour prendre soin des cheveux. Associé à un massage régulier du cuir chevelu, il aide à garder des cheveux plus forts, plus brillants et moins cassants.</p>",[("leaf","100 % rituel naturel","Un soin simple, sans produits agressifs."),("refresh","Régularité = résultats","2 à 3 fois par semaine, pendant plusieurs semaines."),("sparkle","Brillance","Des cheveux plus doux et lumineux.")]),
    "faq": [("En combien de temps vais-je voir des résultats ?","<p>La brillance et la douceur se voient rapidement. Pour la force et la densité, comptez plusieurs semaines d'utilisation régulière (2 à 3 fois par semaine).</p>"),("Convient-elle à tous les types de cheveux ?","<p>Oui : cheveux lisses, bouclés, frisés, colorés. Sur les cheveux gras, appliquez-la uniquement sur le cuir chevelu, avant le shampoing.</p>"),("Les hommes peuvent-ils l'utiliser ?","<p>Oui, elle convient aussi bien aux hommes qu'aux femmes, y compris sur la barbe.</p>"),("Combien de temps dure un flacon ?","<p>À raison de 2 à 3 applications par semaine, un flacon dure environ un mois.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Mes cheveux cassent moins","Après un mois, moins de cheveux dans la brosse et ils sont plus brillants.","Amel","Tizi Ouzou"),("Odeur agréable","Je l'applique le soir avant de dormir, l'odeur est fraîche grâce au romarin.","Rania","Constantine"),("Je recommande","Commande confirmée par téléphone, livrée à domicile en 4 jours.","Hiba","Béjaïa")],
  },
  {
    "suffix": "correcteur-posture",
    "handle": "correcteur-de-posture",
    "title": "Correcteur de Posture Ajustable – Dos Droit & Épaules Ouvertes",
    "type": "Bien-être", "tags": "posture, dos, bien-être, santé",
    "variants": [("S-M", 3200, 4900, "POSTURE-SM"),("L-XL", 3200, 4900, "POSTURE-LXL")],
    "option": "Taille",
    "badge": "Bien-être · Fini le dos voûté",
    "seo": "Correcteur de posture ajustable et discret : épaules en arrière, dos droit. Homme et femme. Paiement à la livraison en Algérie.",
    "body": "<p>Des heures sur le téléphone, devant l'ordinateur ou au volant ? Le <strong>Correcteur de Posture</strong> ramène doucement les épaules en arrière et vous rappelle de vous tenir droit tout au long de la journée.</p><p>Léger, respirant et réglable, il se porte discrètement sous les vêtements, au travail comme à la maison.</p><ul><li>Pour homme et femme</li><li>Sangles réglables et rembourrées</li><li>Invisible sous un pull ou une chemise</li></ul>",
    "benefits": "Ramène les épaules en arrière\nAide à garder le dos droit au quotidien\nDiscret sous les vêtements\nRespirant, léger et rembourré\nSangles réglables, homme et femme",
    "trust": [("heart","Homme & femme"),("refresh","Réglable"),("shield","Discret")],
    "usage": "<ol><li>Enfilez le correcteur comme un sac à dos, la partie centrale entre les omoplates.</li><li>Ajustez les sangles pour que les épaules soient légèrement tirées en arrière, sans gêne ni douleur.</li><li>Portez-le 20 à 30 minutes par jour au début, puis augmentez progressivement jusqu'à 2 heures.</li></ol>",
    "precautions": "<ul><li>Ne serrez pas trop : vous devez pouvoir respirer et bouger librement.</li><li>Ne le portez pas pour dormir.</li><li>Ce produit ne remplace pas un avis médical. En cas de douleurs persistantes, de scoliose ou de blessure, consultez un médecin.</li></ul>",
    "steps": [("check-circle","Enfilez","Comme un sac à dos, centré entre les omoplates."),("refresh","Ajustez","Épaules légèrement en arrière, sans serrer."),("clock","Progressivement","20 à 30 min par jour au début, puis plus longtemps.")],
    "split": ("Votre rappel de posture au quotidien","<p>Téléphone, ordinateur, voiture : nous passons la journée penchés en avant. Le correcteur maintient doucement vos épaules en arrière et habitue votre corps à se tenir droit.</p>",[("heart","Plus de confiance","Une silhouette droite et des épaules ouvertes."),("shield","Discret","Invisible sous vos vêtements."),("refresh","Confortable","Léger, respirant et entièrement réglable.")]),
    "faq": [("Quelle taille choisir ?","<p>S-M pour un tour de poitrine d'environ 70 à 95 cm, L-XL pour environ 95 à 120 cm. Les sangles sont réglables dans chaque taille. En cas de doute, contactez-nous.</p>"),("Combien de temps le porter par jour ?","<p>Commencez par 20 à 30 minutes, puis augmentez progressivement jusqu'à 2 heures par jour.</p>"),("Est-ce visible sous les vêtements ?","<p>Il est fin et se porte discrètement sous un t-shirt, une chemise ou un pull.</p>"),("Est-ce que ça soigne le mal de dos ?","<p>C'est un accessoire de bien-être qui aide à adopter une meilleure posture. Il ne remplace pas un traitement : en cas de douleurs, consultez un médecin.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Je me tiens plus droit","Je travaille sur ordinateur toute la journée, ça m'aide à garder les épaules en arrière.","Sofiane","Alger"),("Confortable","Bien rembourré, je le porte sous ma chemise et personne ne le voit.","Walid","Oran"),("Bon rapport qualité-prix","Reçu en 3 jours, payé à la livraison. Taille L-XL parfaite.","Nadia","Médéa")],
  },
]

def blk(t, s=None):
    return {"type": t, "settings": s or {}}

def blocks(lst):
    b, o = {}, []
    for i, (t, s) in enumerate(lst):
        k = f"{t}_{i}"
        b[k] = blk(t, s); o.append(k)
    return b, o

def product_template(p):
    main = [
        ("badge", {"text": p["badge"]}),
        ("title", {}),
        ("price", {}),
        ("benefits", {"items": p["benefits"]}),
        ("variant_picker", {}),
        ("stock", {"threshold": 10}),
        ("cod_form", {}),
        ("whatsapp", {}),
        ("cod_badges", {}),
        ("trust", {"icon_1": p["trust"][0][0], "text_1": p["trust"][0][1], "icon_2": p["trust"][1][0], "text_2": p["trust"][1][1], "icon_3": p["trust"][2][0], "text_3": p["trust"][2][1]}),
        ("collapsible", {"icon": "sparkle", "heading": "Description", "content": "", "show_description": True, "open": True}),
        ("collapsible", {"icon": "check-circle", "heading": "Mode d'emploi", "content": p["usage"]}),
        ("collapsible", {"icon": "shield", "heading": "Précautions", "content": p["precautions"]}),
        ("collapsible", {"icon": "truck", "heading": "Livraison & paiement", "content": LIVRAISON}),
    ]
    mb, mo = blocks(main)
    split_title, split_text, feats = p["split"]
    fb, fo = blocks([("feature", {"icon": i, "title": t, "text": x}) for i, t, x in feats])
    sb, so = blocks([("step", {"icon": i, "title": t, "text": x}) for i, t, x in p["steps"]])
    qb, qo = blocks([("question", {"question": q, "answer": a}) for q, a in p["faq"]])
    rb, ro = blocks([("review", {"rating": 5, "title": t, "quote": q, "author": a, "location": l, "verified": True}) for t, q, a, l in p["reviews"]])
    tb, to = blocks([
        ("item", {"icon": "cash", "title": "Paiement à la livraison", "text": "Payez en espèces à la réception"}),
        ("item", {"icon": "truck", "title": "Livraison 58 wilayas", "text": "À domicile ou au bureau"}),
        ("item", {"icon": "phone", "title": "Confirmation par téléphone", "text": "Sous 24h après votre commande"}),
        ("item", {"icon": "refresh", "title": "Échange facile", "text": "Produit non conforme ? On l'échange"}),
    ])
    sections = {
        "main": {"type": "main-product", "blocks": mb, "block_order": mo, "settings": {"color_scheme": "default", "sticky_info": False, "sticky_bar": True}},
        "trust": {"type": "trust-bar", "blocks": tb, "block_order": to, "settings": {"color_scheme": "alt"}},
        "why": {"type": "image-with-text", "blocks": fb, "block_order": fo, "settings": {"eyebrow": "Pourquoi l'adopter", "heading": split_title, "text": split_text, "button_label": "Je commande", "button_link": "#cod-main", "image_position": "left", "color_scheme": "default"}},
        "how": {"type": "cod-steps", "blocks": sb, "block_order": so, "settings": {"eyebrow": "Simple et rapide", "heading": "Comment l'utiliser ?", "button_label": "", "color_scheme": "alt"}},
        "reviews": {"type": "testimonials", "blocks": rb, "block_order": ro, "settings": {"eyebrow": "Avis clients", "heading": "Ils l'ont adopté", "average": 4.8, "summary": "avis de nos clients", "color_scheme": "default"}},
        "order": {"type": "cod-steps", "blocks": blocks([
            ("step", {"icon": "box", "title": "Remplissez le formulaire", "text": "Nom, téléphone et wilaya : 30 secondes suffisent."}),
            ("step", {"icon": "phone", "title": "On vous appelle", "text": "Nous confirmons votre commande par téléphone."}),
            ("step", {"icon": "truck", "title": "Livraison rapide", "text": "À domicile ou au bureau, en 2 à 5 jours."}),
            ("step", {"icon": "cash", "title": "Payez à la réception", "text": "En espèces, directement au livreur."})])[0],
            "settings": {"eyebrow": "Paiement à la livraison", "heading": "Comment commander ?", "button_label": "Je commande maintenant", "button_link": "#cod-main", "color_scheme": "dark"}},
        "faq": {"type": "faq", "blocks": qb, "block_order": qo, "settings": {"eyebrow": "Vos questions", "heading": "Questions fréquentes", "color_scheme": "default"}},
    }
    sections["order"]["block_order"] = list(sections["order"]["blocks"].keys())
    return {"sections": sections, "order": ["main", "trust", "why", "how", "reviews", "order", "faq"]}

for p in PRODUCTS:
    with open(f"templates/product.{p['suffix']}.json", "w", encoding="utf-8") as f:
        json.dump(product_template(p), f, ensure_ascii=False, indent=2)

# CSV d'import Shopify
cols = ["Handle","Title","Body (HTML)","Vendor","Type","Tags","Published","Option1 Name","Option1 Value","Variant SKU","Variant Grams","Variant Inventory Tracker","Variant Inventory Qty","Variant Inventory Policy","Variant Fulfillment Service","Variant Price","Variant Compare At Price","Variant Requires Shipping","Variant Taxable","Image Src","Image Position","Image Alt Text","Gift Card","SEO Title","SEO Description","Status"]
with open("produits-shopify.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, fieldnames=cols); w.writeheader()
    for p in PRODUCTS:
        for i, (val, price, cmp, sku) in enumerate(p["variants"]):
            row = {c: "" for c in cols}
            row.update({"Handle": p["handle"], "Option1 Value": val, "Variant SKU": sku, "Variant Grams": 300,
                        "Variant Inventory Tracker": "shopify", "Variant Inventory Qty": 100, "Variant Inventory Policy": "deny",
                        "Variant Fulfillment Service": "manual", "Variant Price": f"{price:.2f}", "Variant Compare At Price": f"{cmp:.2f}",
                        "Variant Requires Shipping": "TRUE", "Variant Taxable": "FALSE"})
            if i == 0:
                row.update({"Title": p["title"], "Body (HTML)": p["body"], "Vendor": "Éclat", "Type": p["type"], "Tags": p["tags"],
                            "Published": "TRUE", "Option1 Name": p["option"], "Gift Card": "FALSE",
                            "SEO Title": p["title"], "SEO Description": p["seo"], "Status": "active"})
            w.writerow(row)
print("ok", len(PRODUCTS))
