# -*- coding: utf-8 -*-
"""Contenu des produits : génère templates/product.<suffixe>.json et produits-shopify.csv.
Lancer depuis la racine du dépôt : python3 tools/products.py"""
import csv, json

LIVRAISON = "<p>Livraison partout au Tchad : 24 à 48h à N'Djamena, 3 à 7 jours en province, à domicile ou en point de retrait. Vous payez en espèces au livreur à la réception du colis. Un conseiller vous appelle avant l'expédition pour confirmer votre commande.</p>"

PRODUCTS = [
  {
    "suffix": "creme-depilatoire",
    "handle": "creme-depilatoire",
    "title": "Crème Dépilatoire Douce – Peau Lisse en Quelques Minutes",
    "type": "Épilation", "tags": "épilation, corps, best-seller",
    "variants": [("Default Title", 7500, 12000, "CREME-EPIL-100")],
    "option": "Title",
    "badge": "Best-seller · Épilation sans douleur",
    "seo": "Crème dépilatoire douce 100 g : retirez les poils en quelques minutes, sans rasoir ni douleur. Paiement à la livraison partout au Tchad.",
    "body": "<p>Fini le rasoir, les coupures et la cire qui fait mal. La <strong>Crème Dépilatoire Douce</strong> élimine les poils en quelques minutes et laisse la peau lisse et douce.</p><p>Sa texture crémeuse s'étale facilement et ne coule pas. Sa formule contient des actifs qui prennent soin de la peau.</p><ul><li>Tube de 100 g, pratique à emporter</li><li>Pour les jambes, les bras et les aisselles</li><li>Sans douleur, sans irritation de rasoir</li><li>Pas de poils coupés « piquants » comme avec le rasoir</li></ul>",
    "benefits": "Épilation rapide, sans douleur ni rasoir\nAgit en 3 à 5 minutes seulement\nPeau lisse et douce, sans irritation de rasoir\nFormule enrichie en actifs soin de la peau\nJambes, bras et aisselles · tube de 100 g",
    "trust": [("leaf","Soin de la peau"),("clock","3 à 5 min"),("heart","Sans douleur")],
    "usage": "<ol><li>Appliquez une couche épaisse et uniforme de crème sur une peau propre et sèche, sans frotter.</li><li>Laissez agir 3 à 5 minutes. Si les poils ne partent pas encore facilement, attendez un peu plus, sans jamais dépasser 10 minutes.</li><li>Retirez la crème avec une spatule ou un gant humide, à rebrousse-poil, puis rincez abondamment à l'eau tiède.</li></ol>",
    "precautions": "<ul><li>Faites un test sur une petite zone 24h avant la première utilisation.</li><li>Ne pas utiliser sur le visage, les zones intimes, une peau irritée, blessée ou récemment rasée.</li><li>Évitez le soleil, le parfum et le déodorant dans les 24h suivant l'application.</li><li>Tenir hors de portée des enfants. Usage externe uniquement.</li></ul>",
    "steps": [("droplet","Appliquez","Une couche épaisse de crème sur la zone à épiler, sans frotter."),("clock","Patientez","3 à 5 minutes, le temps que la formule agisse."),("sparkle","Retirez & rincez","Avec une spatule, puis à l'eau tiède : la peau est lisse.")],
    "split": ("Pourquoi elle va remplacer votre rasoir","<p>Le rasoir coupe le poil à la surface : il repousse vite et pique. La crème dépilatoire agit plus près de la racine, pour une peau douce plus longtemps, sans coupure ni bouton de rasage.</p>",[("heart","Zéro douleur","Contrairement à la cire et à l'épilateur électrique."),("shield","Zéro coupure","Pas de lame, pas de risque de vous couper."),("leaf","Douce pour la peau","Formule avec des actifs soin de la peau.")]),
    "faq": [("Est-ce que ça fait mal ?","<p>Non. La crème agit sur le poil sans arrachage : l'épilation est indolore.</p>"),("Combien de temps dure le résultat ?","<p>Plus longtemps qu'un rasage, en général une à deux semaines selon la pilosité de chacun. Les poils repoussent plus doux qu'après un rasoir.</p>"),("Puis-je l'utiliser sur le visage ou le maillot ?","<p>Non. Elle est conçue pour les jambes, les bras et les aisselles uniquement.</p>"),("Combien d'utilisations dans un tube ?","<p>Un tube de 100 g permet plusieurs applications, selon la surface à épiler (par exemple les deux jambes ou les aisselles).</p>"),("J'ai la peau sensible, est-ce adapté ?","<p>Faites toujours un test sur une petite zone 24h avant. S'il n'y a ni rougeur ni picotement, vous pouvez l'utiliser normalement.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis. Aucun paiement en ligne.</p>")],
    "reviews": [("Très efficace","Mes jambes sont toutes douces et sans douleur. Je ne reviens plus au rasoir.","Fatimé","N'Djamena"),("Pratique et rapide","5 minutes sous la douche et c'est fini. Colis reçu en 3 jours, payé au livreur.","Achta","Abéché"),("Bon produit","Aucune irritation sur mes aisselles alors que j'ai la peau sensible.","Hawa","Sarh")],
  },
  {
    "suffix": "bandes-blanchiment",
    "handle": "bandes-blanchiment-dentaire",
    "title": "Bandes de Blanchiment Dentaire – Sourire Éclatant",
    "type": "Soin dentaire", "tags": "dents, blanchiment, sourire, best-seller",
    "variants": [("Cure 7 jours (14 bandes)", 10000, 15000, "STRIPS-14"),("Cure 14 jours (28 bandes)", 17500, 25000, "STRIPS-28")],
    "option": "Cure",
    "badge": "Tendance · Sourire plus blanc à la maison",
    "seo": "Bandes de blanchiment dentaire : un sourire plus blanc à la maison, en 30 minutes par jour. Paiement à la livraison au Tchad.",
    "body": "<p>Retrouvez un sourire plus blanc sans aller chez le dentiste. Les <strong>Bandes de Blanchiment Dentaire</strong> atténuent les taches laissées par le café, le thé et la cigarette.</p><p>Elles adhèrent aux dents, ne glissent pas et se portent discrètement pendant 30 minutes : vous pouvez parler et vaquer à vos occupations.</p><ul><li>Bandes séparées pour le haut et le bas</li><li>Une application par jour</li><li>Effet visible progressivement au fil de la cure</li></ul>",
    "benefits": "Atténue les taches de café, thé et cigarette\n30 minutes par jour, à la maison\nAdhère bien, ne glisse pas\nBandes haut et bas, discrètes\nFormule douce pour l'émail",
    "trust": [("sparkle","Sourire éclatant"),("clock","30 min / jour"),("shield","Douce pour l'émail")],
    "usage": "<ol><li>Brossez-vous les dents, puis séchez-les légèrement avec un mouchoir.</li><li>Appliquez la bande du haut et celle du bas côté gel contre les dents, et pressez pour bien les faire adhérer.</li><li>Laissez poser 30 minutes, retirez les bandes et rincez-vous la bouche.</li><li>Une application par jour pendant toute la cure.</li></ol>",
    "precautions": "<ul><li>Réservé aux adultes. Déconseillé aux femmes enceintes ou allaitantes.</li><li>Ne pas utiliser en cas de caries, de gencives irritées ou d'appareil dentaire.</li><li>N'agit pas sur les couronnes, facettes et plombages.</li><li>En cas de sensibilité dentaire, espacez les applications ou arrêtez la cure.</li><li>Ne pas avaler. Tenir hors de portée des enfants.</li></ul>",
    "steps": [("sparkle","Brossez","Brossez et séchez légèrement vos dents."),("check-circle","Appliquez","Collez une bande en haut, une en bas, et pressez."),("clock","30 minutes","Retirez, rincez : c'est tout pour aujourd'hui.")],
    "split": ("Un sourire plus blanc, sans dentiste","<p>Le café, le thé et la cigarette ternissent l'émail jour après jour. Les bandes déposent un gel blanchissant directement au contact des dents, pour un sourire plus lumineux au fil de la cure.</p>",[("sparkle","Effet progressif","Votre sourire s'éclaircit jour après jour."),("clock","Seulement 30 min","Pendant que vous faites autre chose."),("heart","Plus de confiance","Souriez sur toutes vos photos.")]),
    "faq": [("Quand vais-je voir un résultat ?","<p>L'effet est progressif. Beaucoup de personnes voient une différence après quelques jours. Le résultat dépend de la teinte de départ et de la régularité.</p>"),("Est-ce que ça abîme les dents ?","<p>Utilisées comme indiqué (30 minutes, une fois par jour), les bandes sont conçues pour un usage à domicile. En cas de sensibilité, espacez les applications.</p>"),("Quelle cure choisir ?","<p>La cure de 7 jours convient pour un coup d'éclat. Pour des dents plus teintées (café, cigarette), choisissez la cure de 14 jours.</p>"),("Puis-je manger avec les bandes ?","<p>Non. Retirez-les avant de manger ou de boire autre chose que de l'eau.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Résultat visible","Mes dents sont plus blanches, je fume et ça a vraiment aidé. Je reprends la cure de 14 jours.","Mahamat","Moundou"),("Facile à utiliser","Les bandes collent bien, je les mets le soir devant la télé.","Zénaba","N'Djamena"),("Satisfaite","Livraison rapide au point de retrait, on m'a appelée pour confirmer. Produit conforme.","Khadidja","Sarh")],
  },
  {
    "suffix": "huile-romarin",
    "handle": "huile-romarin-cheveux",
    "title": "Huile de Romarin – Pousse & Force des Cheveux",
    "type": "Soin cheveux", "tags": "cheveux, romarin, pousse, naturel",
    "variants": [("Default Title", 6500, 10000, "ROMARIN-01")],
    "option": "Title",
    "badge": "Naturel · Le secret des cheveux longs",
    "seo": "Huile de romarin pour cheveux : nourrit le cuir chevelu et fortifie les cheveux. Paiement à la livraison partout au Tchad.",
    "body": "<p>Utilisée depuis des générations, l'huile de romarin est le rituel naturel préféré pour des cheveux plus forts et plus denses.</p><p>Appliquée en massage sur le cuir chevelu, elle le nourrit, stimule la circulation et fortifie les cheveux de la racine aux pointes.</p><ul><li>Fortifie les cheveux fragiles et réduit la casse</li><li>Nourrit le cuir chevelu</li><li>Flacon avec compte-gouttes, facile à doser</li></ul>",
    "benefits": "Fortifie les cheveux et réduit la casse\nStimule le cuir chevelu par le massage\nCheveux plus brillants et plus doux\nIngrédients d'origine naturelle\nCompte-gouttes précis, sans gaspillage",
    "trust": [("leaf","Origine naturelle"),("droplet","Compte-gouttes"),("heart","Tous types de cheveux")],
    "usage": "<ol><li>Appliquez quelques gouttes directement sur le cuir chevelu, raie par raie.</li><li>Massez du bout des doigts pendant 2 à 3 minutes.</li><li>Laissez poser au moins 1 heure, ou toute la nuit, puis faites votre shampoing.</li><li>Utilisez 2 à 3 fois par semaine. Les effets apparaissent avec une utilisation régulière sur plusieurs semaines.</li></ol>",
    "precautions": "<ul><li>Usage externe uniquement. Évitez le contact avec les yeux.</li><li>Faites un test dans le pli du coude 24h avant la première utilisation.</li><li>Femmes enceintes ou allaitantes : demandez l'avis d'un professionnel de santé.</li><li>En cas de chute de cheveux importante ou soudaine, consultez un médecin.</li></ul>",
    "steps": [("droplet","Quelques gouttes","Directement sur le cuir chevelu, raie par raie."),("heart","Massez","2 à 3 minutes pour stimuler le cuir chevelu."),("clock","Laissez agir","1 heure ou toute la nuit, puis shampoing.")],
    "split": ("Le rituel naturel pour des cheveux plus forts","<p>Le romarin est utilisé depuis toujours pour prendre soin des cheveux. Associé à un massage régulier du cuir chevelu, il aide à garder des cheveux plus forts, plus brillants et moins cassants.</p>",[("leaf","100 % rituel naturel","Un soin simple, sans produits agressifs."),("refresh","Régularité = résultats","2 à 3 fois par semaine, pendant plusieurs semaines."),("sparkle","Brillance","Des cheveux plus doux et lumineux.")]),
    "faq": [("En combien de temps vais-je voir des résultats ?","<p>La brillance et la douceur se voient rapidement. Pour la force et la densité, comptez plusieurs semaines d'utilisation régulière (2 à 3 fois par semaine).</p>"),("Convient-elle à tous les types de cheveux ?","<p>Oui : cheveux lisses, bouclés, frisés, colorés. Sur les cheveux gras, appliquez-la uniquement sur le cuir chevelu, avant le shampoing.</p>"),("Les hommes peuvent-ils l'utiliser ?","<p>Oui, elle convient aussi bien aux hommes qu'aux femmes, y compris sur la barbe.</p>"),("Combien de temps dure un flacon ?","<p>À raison de 2 à 3 applications par semaine, un flacon dure environ un mois.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Mes cheveux cassent moins","Après un mois, moins de cheveux dans la brosse et ils sont plus brillants.","Halimé","N'Djamena"),("Odeur agréable","Je l'applique le soir avant de dormir, l'odeur est fraîche grâce au romarin.","Mariam","Moundou"),("Je recommande","Commande confirmée par téléphone, livrée à domicile en 4 jours.","Ruth","Doba")],
  },
  {
    "suffix": "correcteur-posture",
    "handle": "correcteur-de-posture",
    "title": "Correcteur de Posture Ajustable – Dos Droit & Épaules Ouvertes",
    "type": "Bien-être", "tags": "posture, dos, bien-être, santé",
    "variants": [("S-M", 9000, 14000, "POSTURE-SM"),("L-XL", 9000, 14000, "POSTURE-LXL")],
    "option": "Taille",
    "badge": "Bien-être · Fini le dos voûté",
    "seo": "Correcteur de posture ajustable et discret : épaules en arrière, dos droit. Homme et femme. Paiement à la livraison au Tchad.",
    "body": "<p>Des heures sur le téléphone, devant l'ordinateur ou au volant ? Le <strong>Correcteur de Posture</strong> ramène doucement les épaules en arrière et vous rappelle de vous tenir droit tout au long de la journée.</p><p>Léger, respirant et réglable, il se porte discrètement sous les vêtements, au travail comme à la maison.</p><ul><li>Pour homme et femme</li><li>Sangles réglables et rembourrées</li><li>Invisible sous un pull ou une chemise</li></ul>",
    "benefits": "Ramène les épaules en arrière\nAide à garder le dos droit au quotidien\nDiscret sous les vêtements\nRespirant, léger et rembourré\nSangles réglables, homme et femme",
    "trust": [("heart","Homme & femme"),("refresh","Réglable"),("shield","Discret")],
    "usage": "<ol><li>Enfilez le correcteur comme un sac à dos, la partie centrale entre les omoplates.</li><li>Ajustez les sangles pour que les épaules soient légèrement tirées en arrière, sans gêne ni douleur.</li><li>Portez-le 20 à 30 minutes par jour au début, puis augmentez progressivement jusqu'à 2 heures.</li></ol>",
    "precautions": "<ul><li>Ne serrez pas trop : vous devez pouvoir respirer et bouger librement.</li><li>Ne le portez pas pour dormir.</li><li>Ce produit ne remplace pas un avis médical. En cas de douleurs persistantes, de scoliose ou de blessure, consultez un médecin.</li></ul>",
    "steps": [("check-circle","Enfilez","Comme un sac à dos, centré entre les omoplates."),("refresh","Ajustez","Épaules légèrement en arrière, sans serrer."),("clock","Progressivement","20 à 30 min par jour au début, puis plus longtemps.")],
    "split": ("Votre rappel de posture au quotidien","<p>Téléphone, ordinateur, voiture : nous passons la journée penchés en avant. Le correcteur maintient doucement vos épaules en arrière et habitue votre corps à se tenir droit.</p>",[("heart","Plus de confiance","Une silhouette droite et des épaules ouvertes."),("shield","Discret","Invisible sous vos vêtements."),("refresh","Confortable","Léger, respirant et entièrement réglable.")]),
    "faq": [("Quelle taille choisir ?","<p>S-M pour un tour de poitrine d'environ 70 à 95 cm, L-XL pour environ 95 à 120 cm. Les sangles sont réglables dans chaque taille. En cas de doute, contactez-nous.</p>"),("Combien de temps le porter par jour ?","<p>Commencez par 20 à 30 minutes, puis augmentez progressivement jusqu'à 2 heures par jour.</p>"),("Est-ce visible sous les vêtements ?","<p>Il est fin et se porte discrètement sous un t-shirt, une chemise ou un pull.</p>"),("Est-ce que ça soigne le mal de dos ?","<p>C'est un accessoire de bien-être qui aide à adopter une meilleure posture. Il ne remplace pas un traitement : en cas de douleurs, consultez un médecin.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Je me tiens plus droit","Je travaille sur ordinateur toute la journée, ça m'aide à garder les épaules en arrière.","Abakar","N'Djamena"),("Confortable","Bien rembourré, je le porte sous ma chemise et personne ne le voit.","Djimet","Moundou"),("Bon rapport qualité-prix","Reçu en 3 jours, payé à la livraison. Taille L-XL parfaite.","Esther","Mongo")],
  },
  {
    "suffix": "kit-barbe",
    "handle": "kit-croissance-barbe",
    "title": "Kit Croissance Barbe – Sérum + Dermaroller",
    "type": "Soin homme", "tags": "homme, barbe, soin, kit",
    "variants": [("Default Title", 8500, 13000, "BARBE-KIT")],
    "option": "Title",
    "badge": "Homme · Pour une barbe plus fournie",
    "seo": "Kit barbe : sérum 30 ml + dermaroller pour une barbe nourrie et plus dense en apparence. Paiement à la livraison au Tchad.",
    "body": "<p>Barbe clairsemée, poils secs ou qui piquent ? Le <strong>Kit Croissance Barbe</strong> réunit un sérum nourrissant de 30 ml et un dermaroller pour prendre soin de votre barbe et de la peau en dessous.</p><p>Le dermaroller masse et stimule la peau. Le sérum nourrit les poils pour une barbe plus douce, plus brillante et d'apparence plus fournie.</p><ul><li>Sérum 30 ml avec compte-gouttes</li><li>Dermaroller inclus</li><li>Barbe plus douce, poils moins secs</li></ul>",
    "benefits": "Nourrit la barbe et la peau en dessous\nBarbe plus douce, plus brillante\nAspect plus dense et plus soigné\nDermaroller inclus pour masser la peau\nSérum 30 ml avec compte-gouttes",
    "trust": [("heart","Spécial homme"),("droplet","Sérum 30 ml"),("check-circle","Dermaroller inclus")],
    "usage": "<ol><li>Lavez et séchez la barbe et la peau du visage.</li><li>Dermaroller (1 à 2 fois par semaine maximum) : roulez doucement sur les zones clairsemées, sans appuyer, dans plusieurs directions. Désinfectez-le à l'alcool avant et après chaque utilisation.</li><li>Sérum (chaque jour) : appliquez 4 à 6 gouttes et massez jusqu'à la racine des poils. Évitez d'appliquer le sérum juste après le dermaroller si la peau est irritée.</li><li>Utilisez régulièrement pendant plusieurs semaines pour voir la différence.</li></ol>",
    "precautions": "<ul><li>Faites un test sur une petite zone 24h avant la première utilisation.</li><li>N'utilisez pas le dermaroller sur une peau irritée, blessée, avec des boutons ou de l'acné.</li><li>Le dermaroller est personnel : ne le prêtez pas. Remplacez-le s'il est abîmé.</li><li>Évitez le contact avec les yeux. Usage externe uniquement.</li></ul>",
    "steps": [("droplet","Nettoyez","Barbe et peau propres et sèches."),("refresh","Roulez","Dermaroller 1 à 2 fois par semaine, sans appuyer."),("heart","Massez le sérum","Quelques gouttes chaque jour, jusqu'à la racine.")],
    "split": ("Le duo pour une barbe bien entretenue","<p>Une barbe soignée commence par la peau en dessous. Le dermaroller la stimule doucement, le sérum nourrit les poils : votre barbe paraît plus dense, plus douce et plus nette.</p>",[("sparkle","Effet soigné","Une barbe plus brillante et disciplinée."),("droplet","Nourrit","Fini les poils secs qui grattent."),("refresh","Routine simple","Quelques minutes par jour.")]),
    "faq": [("En combien de temps vais-je voir un résultat ?","<p>La barbe est plus douce dès les premiers jours. Pour l'aspect plus fourni, comptez plusieurs semaines d'utilisation régulière. Les résultats varient d'une personne à l'autre.</p>"),("Le dermaroller fait-il mal ?","<p>Non, utilisé doucement et sans appuyer, il donne une simple sensation de picotement.</p>"),("À quelle fréquence utiliser le dermaroller ?","<p>Une à deux fois par semaine maximum. Le sérum, lui, s'utilise tous les jours.</p>"),("Convient-il aux peaux sensibles ?","<p>Faites un test 24h avant. En cas de rougeur ou d'irritation, espacez ou arrêtez l'utilisation.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Barbe plus douce","Ma barbe ne gratte plus et elle est plus brillante. J'utilise le rouleau une fois par semaine.","Abakar","N'Djamena"),("Kit complet","Sérum et rouleau dans le même colis, livré en 2 jours. Payé à la livraison.","Djimet","Moundou"),("Je recommande","Bon produit, l'odeur est agréable et ça pénètre bien.","Mahamat","Abéché")],
  },
  {
    "suffix": "minoxidil",
    "handle": "minoxidil-5-kit-6-mois",
    "title": "Minoxidil 5 % Kirkland – Kit 6 Mois + Dermaroller",
    "type": "Soin homme", "tags": "homme, cheveux, chute de cheveux, minoxidil, kit",
    "variants": [("Kit 6 mois (6 flacons + dermaroller + pipette)", 35000, 50000, "MINOX-6M"),("1 mois (1 flacon)", 8000, 10000, "MINOX-1M")],
    "option": "Format",
    "badge": "Homme · Chute de cheveux héréditaire",
    "seo": "Minoxidil 5 % Kirkland, kit 6 mois avec dermaroller et pipette doseuse. Pour la chute de cheveux héréditaire chez l'homme. Paiement à la livraison au Tchad.",
    "body": "<p>Le <strong>Minoxidil 5 %</strong> est l'actif de référence contre la chute de cheveux héréditaire chez l'homme, sur le sommet du crâne. Ce kit contient de quoi suivre une cure complète de 6 mois.</p><ul><li>6 flacons de 60 ml de solution Minoxidil 5 % Kirkland Signature (1 flacon = 1 mois)</li><li>1 pipette doseuse de 1 ml</li><li>1 dermaroller</li></ul><p>Les premiers résultats apparaissent généralement après 2 à 4 mois d'utilisation deux fois par jour. Le traitement doit être poursuivi pour garder les résultats.</p>",
    "benefits": "Minoxidil 5 %, l'actif de référence pour l'homme\nAide à faire repousser les cheveux sur le sommet du crâne\nCure complète de 6 mois (6 flacons de 60 ml)\nPipette doseuse 1 ml et dermaroller inclus\nRésultats visibles en général après 2 à 4 mois",
    "trust": [("flask","Minoxidil 5 %"),("clock","Cure 6 mois"),("check-circle","Kit complet")],
    "usage": "<ol><li>Sur cheveux et cuir chevelu secs, remplissez la pipette jusqu'au trait de 1 ml.</li><li>Appliquez 1 ml sur les zones dégarnies, 2 fois par jour (matin et soir), et étalez du bout des doigts.</li><li>Lavez-vous les mains après l'application. Attendez 2 à 4 heures avant de mouiller les cheveux ou de dormir.</li><li>Dermaroller : 1 fois par semaine maximum, sur un cuir chevelu propre. N'appliquez pas le Minoxidil dans les 24h qui suivent l'utilisation du dermaroller.</li><li>Ne dépassez pas 2 ml par jour : en mettre plus n'accélère pas les résultats.</li></ol>",
    "precautions": "<ul><li><strong>Réservé aux hommes adultes.</strong> Ne pas utiliser chez la femme (la concentration à 5 % est destinée aux hommes), ni chez les moins de 18 ans.</li><li>Ne convient pas si votre chute de cheveux est soudaine, en plaques, sans antécédent familial, ou si le cuir chevelu est rouge, irrité ou douloureux.</li><li>Arrêtez et consultez un médecin en cas de douleurs dans la poitrine, de battements de cœur rapides, de vertiges ou d'évanouissement, de gonflement des mains ou des pieds, ou de prise de poids soudaine.</li><li>Une chute de cheveux temporaire est possible pendant les premières semaines : c'est normal, continuez le traitement.</li><li>Si vous avez un problème de cœur ou de tension, demandez l'avis d'un médecin avant utilisation.</li><li>Produit inflammable (contient de l'alcool). Évitez les yeux. Tenir hors de portée des enfants et des animaux.</li></ul>",
    "steps": [("droplet","1 ml","Avec la pipette, sur les zones dégarnies, cuir chevelu sec."),("clock","2 fois par jour","Matin et soir, chaque jour, sans interruption."),("refresh","Patience","Premiers résultats en général après 2 à 4 mois.")],
    "split": ("Une cure complète pour toute la durée du traitement","<p>Le Minoxidil agit dans la durée : il faut l'appliquer deux fois par jour pendant plusieurs mois pour voir des résultats. Avec ce kit de 6 mois, vous avez tout ce qu'il faut du début à la fin.</p>",[("flask","Actif de référence","Minoxidil 5 %, formule homme."),("clock","6 mois de traitement","6 flacons de 60 ml, 1 par mois."),("check-circle","Accessoires inclus","Pipette 1 ml et dermaroller.")]),
    "faq": [("Pour qui est ce produit ?","<p>Pour les hommes adultes qui perdent leurs cheveux progressivement sur le sommet du crâne, avec souvent des antécédents dans la famille (chute héréditaire).</p>"),("Quand verrai-je des résultats ?","<p>Il faut en général 2 à 4 mois d'utilisation deux fois par jour. Les résultats varient selon les personnes. Si rien ne change après 4 mois, arrêtez et demandez conseil à un médecin.</p>"),("Mes cheveux tombent plus au début, est-ce normal ?","<p>Oui, une chute temporaire peut se produire les premières semaines : les cheveux affaiblis laissent la place à de nouveaux. Continuez le traitement.</p>"),("Que se passe-t-il si j'arrête ?","<p>Les cheveux qui ont repoussé grâce au traitement peuvent retomber dans les mois qui suivent l'arrêt. Il faut continuer pour garder les résultats.</p>"),("Les femmes peuvent-elles l'utiliser ?","<p>Non, pas cette concentration à 5 %. Elle est destinée aux hommes.</p>"),("Comment se passe le paiement ?","<p>Vous payez en espèces au livreur, à la réception de votre colis.</p>")],
    "reviews": [("Kit complet","Tout est dans le colis : 6 flacons, la pipette et le rouleau. Livré à N'Djamena en 48h.","Abdelkerim","N'Djamena"),("Je suis le traitement","Je l'utilise matin et soir depuis 3 mois, je commence à voir du duvet sur le sommet.","Moussa","Sarh"),("Service sérieux","On m'a appelé pour confirmer et bien expliquer comment l'utiliser.","Idriss","Moundou")],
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
        ("item", {"icon": "truck", "title": "Livraison partout au Tchad", "text": "À domicile ou en point de retrait"}),
        ("item", {"icon": "phone", "title": "Confirmation par téléphone", "text": "Sous 24h après votre commande"}),
        ("item", {"icon": "refresh", "title": "Échange facile", "text": "Produit non conforme ? On l'échange"}),
    ])
    sections = {
        "main": {"type": "main-product", "blocks": mb, "block_order": mo, "settings": {"color_scheme": "default", "sticky_info": False, "sticky_bar": True}},
        "trust": {"type": "trust-bar", "blocks": tb, "block_order": to, "settings": {"color_scheme": "alt"}},
        "why": {"type": "image-with-text", "blocks": fb, "block_order": fo, "settings": {"eyebrow": "Pourquoi l'adopter", "heading": split_title, "text": split_text, "button_label": "Je commande", "button_link": "#commander", "image_position": "left", "color_scheme": "default"}},
        "how": {"type": "cod-steps", "blocks": sb, "block_order": so, "settings": {"eyebrow": "Simple et rapide", "heading": "Comment l'utiliser ?", "button_label": "", "color_scheme": "alt"}},
        "reviews": {"type": "testimonials", "blocks": rb, "block_order": ro, "settings": {"eyebrow": "Avis clients", "heading": "Ils l'ont adopté", "average": 4.8, "summary": "avis de nos clients", "color_scheme": "default"}},
        "order": {"type": "cod-steps", "blocks": blocks([
            ("step", {"icon": "box", "title": "Remplissez le formulaire", "text": "Nom, téléphone et ville : 30 secondes suffisent."}),
            ("step", {"icon": "phone", "title": "On vous appelle", "text": "Nous confirmons votre commande par téléphone."}),
            ("step", {"icon": "truck", "title": "Livraison rapide", "text": "À domicile ou en point de retrait, en 24 à 72h."}),
            ("step", {"icon": "cash", "title": "Payez à la réception", "text": "En espèces, directement au livreur."})])[0],
            "settings": {"eyebrow": "Paiement à la livraison", "heading": "Comment commander ?", "button_label": "Je commande maintenant", "button_link": "#commander", "color_scheme": "dark"}},
        "faq": {"type": "faq", "blocks": qb, "block_order": qo, "settings": {"eyebrow": "Vos questions", "heading": "Questions fréquentes", "color_scheme": "default"}},
    }
    sections["order"]["block_order"] = list(sections["order"]["blocks"].keys())
    art = {"creme-depilatoire": "mousse", "bandes-blanchiment": "strips", "huile-romarin": "romarin", "correcteur-posture": "posture", "kit-barbe": "barbe", "minoxidil": "minoxidil"}.get(p["suffix"], "collage")
    words = split_title.split(" ")
    sections["why"]["settings"].update({"heading": " ".join(words[:-2]) + " [" + " ".join(words[-2:]) + "]", "fallback_art": art})
    sections["how"]["settings"]["heading"] = "Comment [l'utiliser] ?"
    sections["order"]["settings"]["heading"] = "Commander en [4 étapes]"
    sections["faq"]["settings"]["heading"] = "Questions [fréquentes]"
    sections["reviews"]["settings"]["heading"] = "Ils l'ont [adopté]"
    marquee_items = ["Paiement à la livraison", "Livraison partout au Tchad", "Confirmation par téléphone", "Échange facile"]
    sections["marquee"] = {"type": "marquee", "blocks": {f"m{i}": {"type": "item", "settings": {"text": x}} for i, x in enumerate(marquee_items)}, "block_order": [f"m{i}" for i in range(len(marquee_items))], "settings": {"style": "gradient", "speed": 30}}
    sections["trust"]["settings"]["color_scheme"] = "default"
    return {"sections": sections, "order": ["main", "marquee", "trust", "why", "how", "reviews", "order", "faq"]}

for p in PRODUCTS:
    with open(f"templates/product.{p['suffix']}.json", "w", encoding="utf-8") as f:
        json.dump(product_template(p), f, ensure_ascii=False, indent=2)

# Modèle par défaut "product.json" : contient les textes des 6 produits.
# Chaque bloc porte un réglage "only" (mot du lien du produit) : le thème n'affiche
# que les textes du produit ouvert. Aucun modèle à choisir dans l'admin Shopify.
MATCH = {"creme-depilatoire": "epilat", "bandes-blanchiment": "blanchiment", "huile-romarin": "romarin",
         "correcteur-posture": "posture", "kit-barbe": "barbe", "minoxidil": "minoxidil"}
SPECIFIC_MAIN = {"badge", "benefits", "trust"}

def auto_template():
    base = product_template(PRODUCTS[0])
    secs = base["sections"]
    main_b, main_o = {}, []
    # blocs communs du main (titre, prix, formulaire…) + blocs propres à chaque produit
    first = True
    for p in PRODUCTS:
        t = product_template(p)
        m = t["sections"]["main"]
        for k in m["block_order"]:
            b = m["blocks"][k]
            st = b["settings"]
            specific = b["type"] in SPECIFIC_MAIN or (b["type"] == "collapsible" and st.get("heading") in ("Mode d'emploi", "Précautions"))
            if specific:
                nk = f"{MATCH[p['suffix']]}_{k}"
                main_b[nk] = {"type": b["type"], "settings": dict(st, only=MATCH[p["suffix"]])}
                main_o.append(nk)
            elif first:
                main_b[k] = b; main_o.append(k)
        first = False
    # remettre dans l'ordre logique : badge avant le titre, etc.
    order_types = ["badge", "title", "price", "benefits", "variant_picker", "stock", "cod_form", "whatsapp", "cod_badges", "trust", "collapsible"]
    def rank(k):
        b = main_b[k]; r = order_types.index(b["type"])
        if b["type"] == "collapsible":
            h = b["settings"].get("heading"); r += {"Description": 0, "Mode d'emploi": .1, "Précautions": .2}.get(h, .3)
        return (r, orig.index(k))
    orig = list(main_o)
    main_o.sort(key=rank)
    secs["main"]["blocks"], secs["main"]["block_order"] = main_b, main_o

    def merge(name):
        bl, od = {}, []
        for p in PRODUCTS:
            sec = product_template(p)["sections"][name]
            for k in sec["block_order"]:
                nk = f"{MATCH[p['suffix']]}_{k}"
                bl[nk] = {"type": sec["blocks"][k]["type"], "settings": dict(sec["blocks"][k]["settings"], only=MATCH[p["suffix"]])}
                od.append(nk)
        secs[name]["blocks"], secs[name]["block_order"] = bl, od
    for name in ("how", "reviews", "faq"):
        merge(name)

    order = ["main", "marquee", "trust"]
    del secs["why"]
    for p in PRODUCTS:
        why = product_template(p)["sections"]["why"]
        why["settings"]["only"] = MATCH[p["suffix"]]
        key = f"why_{MATCH[p['suffix']]}"
        secs[key] = why; order.append(key)
    order += ["how", "reviews", "order", "faq"]
    for k in secs:
        for b in secs[k].get("blocks", {}).values():
            assert len(secs[k]["block_order"]) <= 50
    return {"sections": secs, "order": order}

with open("templates/product.json", "w", encoding="utf-8") as f:
    json.dump(auto_template(), f, ensure_ascii=False, indent=2)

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
                row.update({"Title": p["title"], "Body (HTML)": p["body"], "Vendor": "Dzlishop", "Type": p["type"], "Tags": p["tags"],
                            "Published": "TRUE", "Option1 Name": p["option"], "Gift Card": "FALSE",
                            "SEO Title": p["title"], "SEO Description": p["seo"], "Status": "active"})
            w.writerow(row)
print("ok", len(PRODUCTS))
