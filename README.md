# Éclat : thème Shopify santé & beauté, paiement à la livraison (Tchad, FCFA)

Thème Shopify Online Store 2.0 en français, design « Glow » : dégradés rose et pêche, animations à l'apparition, cartes produit soignées, vidéos verticales façon TikTok. Pensé pour la vente en **paiement à la livraison** au Tchad.

## 1. Régler la boutique (à faire en premier)

1. **Paramètres › Détails de la boutique › Devise de la boutique** : choisissez **Franc CFA BEAC (XAF)**. Faites-le *avant* d'importer les produits : les prix du fichier CSV sont en FCFA.
2. **Paramètres › Paiements › Moyens de paiement manuels › Ajouter › Paiement à la livraison (COD)**.
3. **Paramètres › Paiement (checkout) › Coordonnées du client** : choisissez **Téléphone ou e-mail**, pour qu'un client puisse commander avec son seul numéro.
4. **Paramètres › Expédition et livraison** : créez une zone **Tchad** avec vos tarifs, par exemple N'Djamena 1 000 FCFA et provinces 2 000 FCFA. Ce sont ces tarifs qui sont réellement facturés : gardez les mêmes montants dans le formulaire du thème (voir point 5).

## 2. Installer le thème

**Boutique en ligne › Thèmes › Ajouter un thème › Importer un fichier zip** › `eclat-theme.zip` › **Personnaliser** › **Publier**.

## 3. Importer les 6 produits

**Produits › Importer** › `produits-shopify.csv`

| Produit | Prix | Prix barré | Choix |
|---|---|---|---|
| Crème Dépilatoire Douce (100 g) | 7 500 FCFA | 12 000 FCFA | – |
| Bandes de Blanchiment Dentaire | 10 000 / 17 500 FCFA | 15 000 / 25 000 FCFA | Cure 7 jours / 14 jours |
| Huile de Romarin – Pousse & Force | 6 500 FCFA | 10 000 FCFA | – |
| Correcteur de Posture Ajustable | 9 000 FCFA | 14 000 FCFA | S-M / L-XL |
| Kit Croissance Barbe (sérum + dermaroller) | 8 500 FCFA | 13 000 FCFA | – |
| Minoxidil 5 % Kirkland | 35 000 / 8 000 FCFA | 50 000 / 10 000 FCFA | Kit 6 mois / 1 mois |

Ensuite, sur chaque produit :
- **Modèle de thème** : rien à faire. Le modèle par défaut affiche automatiquement les bons textes (mode d'emploi, précautions, FAQ, avis) selon le lien du produit : il doit contenir `epilat`, `blanchiment`, `romarin`, `posture`, `barbe` ou `minoxidil`, ce qui est le cas après l'import du CSV. Les modèles séparés (`bandes-blanchiment`, etc.) restent disponibles si vous préférez.
- **Photos** : ajoutez-les au produit. Celles de `photos-produits.zip` sont prêtes à l'emploi. Tant qu'un produit n'a pas de photo, le thème affiche vos photos intégrées (crème, bandes, posture, barbe, minoxidil) ou une illustration (romarin). Les photos ajoutées sur le produit sont aussi celles qui apparaissent au panier, au paiement et sur Google.

> **Minoxidil :** c'est un médicament (traitement de la chute de cheveux). Avant de le vendre, vérifiez auprès des autorités sanitaires du Tchad s'il faut une autorisation. La fiche produit indique les précautions d'emploi (hommes adultes uniquement, effets à surveiller) : gardez-les.

## 4. Ajouter vos vidéos

Les vidéos ne peuvent pas être mises dans le ZIP. Ajoutez-les dans **Personnaliser** :
- **Accueil › section « Vidéos clientes (reels) »** › cliquez sur chaque vidéo › **Sélectionner une vidéo** › importez. Le format idéal est vertical (9:16), de 5 à 20 secondes, en MP4. Liez chaque vidéo à son produit (« Produit lié »).
- **Fiche produit** › **Ajouter un bloc › Vidéo** : la vidéo s'affiche à côté du formulaire de commande.
- **Section « Vidéo avec texte »** : pour une démonstration, à partir d'un fichier ou d'un lien YouTube.
- **Bannière d'accueil › Vidéo de fond** (optionnel).

## 5. Réglages du paiement à la livraison

**Personnaliser › Paramètres du thème › Paiement à la livraison** :
- **Liste des régions** : les 23 provinces du Tchad. Les frais optionnels se notent sur chaque ligne au format `Nom | domicile | point de retrait`, par exemple `N'Djamena | 1000 | 500`. Sans frais, ce sont ceux du bloc « Formulaire COD » qui s'appliquent (2 000 / 1 000 FCFA par défaut).
- **Format du téléphone** : numéros tchadiens à 8 chiffres, avec ou sans +235.

Fonctionnement : le client remplit son nom, son téléphone, sa province, sa ville et le mode de livraison. Le total se calcule en direct. Au clic, ses informations sont enregistrées dans la commande (« Attributs supplémentaires ») pour l'appel de confirmation. Le client arrive ensuite sur la page de paiement Shopify, avec ses coordonnées déjà remplies, et valide sa commande.

> Pour une commande en **une seule étape**, sans passer par la page de paiement Shopify, il faut une application de formulaire COD (EasySell, Releasit…).

## Astuces de mise en forme

- Dans les titres, mettez des mots **[entre crochets]** pour les afficher en dégradé. Exemple : `Votre beauté, [livrée chez vous]`.
- Couleurs, polices et arrondis : **Paramètres du thème › Couleurs / Typographie / Mise en page**.

## À faire avant le lancement

- Remplacez les avis d'exemple par de **vrais** avis clients, ou retirez la section.
- Vérifiez chaque description par rapport au produit réel : contenance, composition, tailles.
- Saisissez votre numéro WhatsApp dans le bloc WhatsApp (format international, ex. 23566123456).
- Pied de page : votre téléphone et vos horaires.

## Modifier les textes des produits

Les textes des 4 fiches produit et le CSV sont générés par `tools/products.py`. Modifiez ce fichier, puis lancez `python3 tools/products.py`.
