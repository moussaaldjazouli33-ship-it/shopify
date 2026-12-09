# Éclat : thème Shopify santé & beauté avec paiement à la livraison

Thème Shopify Online Store 2.0, en français, pensé pour une boutique avec un seul produit vedette (ou quelques produits) et le **paiement à la livraison (COD)**.

## Installation

1. Shopify Admin › **Boutique en ligne › Thèmes**
2. **Ajouter un thème › Importer un fichier zip** › choisissez `eclat-theme.zip`
3. Cliquez sur **Personnaliser** pour modifier les textes, couleurs et images, puis **Publier**.

## Importer les 4 produits

Le fichier `produits-shopify.csv` contient les 4 produits avec leurs textes, prix en DA, prix barrés et variantes :

| Produit | Prix | Prix barré | Variantes |
|---|---|---|---|
| Crème Dépilatoire Douce (100 g) | 2 900 DA | 4 500 DA | – |
| Bandes de Blanchiment Dentaire | 3 500 / 5 900 DA | 5 500 / 9 000 DA | Cure 7 jours / 14 jours |
| Huile de Romarin – Pousse & Force | 2 500 DA | 3 900 DA | – |
| Correcteur de Posture Ajustable | 3 200 DA | 4 900 DA | S-M / L-XL |

1. **Produits › Importer** › choisissez `produits-shopify.csv` › Importer.
2. Ouvrez chaque produit et ajoutez **vos photos** (celles de votre fournisseur ou les vôtres).
3. Toujours sur la fiche produit, dans **Modèle de thème** (colonne de droite), choisissez le modèle correspondant :
   - Crème dépilatoire → `creme-depilatoire`
   - Bandes de blanchiment → `bandes-blanchiment`
   - Huile de romarin → `huile-romarin`
   - Correcteur de posture → `correcteur-posture`

   Chaque modèle a ses propres textes : bénéfices, mode d'emploi, précautions, FAQ et avis.
4. Ajustez prix et stock (100 par défaut) selon vos coûts. Vérifiez que les descriptions correspondent bien à **votre** produit (composition, contenance, tailles).

Pour modifier les textes des produits en une fois : éditez `tools/products.py`, puis lancez `python3 tools/products.py`.

## Activer le paiement à la livraison (obligatoire)

Le thème affiche le formulaire COD, mais c'est Shopify qui encaisse :

1. **Paramètres › Paiements › Moyens de paiement manuels › Ajouter › Paiement à la livraison (COD)**
2. Si vous n'acceptez que le COD, désactivez les autres moyens de paiement.
3. **Paramètres › Paiement (checkout)** : dans « Coordonnées du client », choisissez **Téléphone ou e-mail**, pour que vos clients puissent commander avec leur seul numéro.
4. **Paramètres › Expédition et livraison** : créez une zone pour votre pays (Algérie par défaut) avec vos tarifs (domicile / bureau). Les frais affichés dans le formulaire sont indicatifs et doivent correspondre à ces tarifs.

## Fonctionnement du formulaire COD (fiche produit)

- La cliente remplit : nom, téléphone, wilaya, commune, adresse et mode de livraison (domicile ou stop desk).
- Le numéro est vérifié (format algérien 05/06/07 par défaut, modifiable dans *Paramètres du thème › Paiement à la livraison*).
- Le total (produit + livraison estimée selon la wilaya) se calcule en direct.
- Au clic, le produit est ajouté au panier et les informations sont enregistrées dans la commande (Nom, Téléphone, Wilaya, Commune, Livraison…). La cliente arrive ensuite sur la page de paiement Shopify avec son adresse pré-remplie : il ne lui reste qu'à valider.
- Les informations apparaissent dans la commande, section « Attributs supplémentaires », pour l'appel de confirmation.

> Pour une commande en **une seule étape**, sans passer par la page de paiement Shopify, il faut une application COD (EasySell, Releasit COD Form…). Elle peut remplacer le bloc « Formulaire COD » ; le reste du thème reste compatible.

## Contenu du thème

| Page | Sections |
|---|---|
| Accueil | Bannière, bandeau de confiance, grille des 4 best-sellers avec bouton « Commander », « Comment commander ? », pourquoi nous choisir, avis clients, FAQ. Sections en plus : produit vedette, avant/après, chiffres, ingrédients, newsletter |
| Produit | Galerie, badge, note, prix barré + % de réduction, bénéfices, variantes, stock, formulaire COD, offres groupées 1/2/3 (optionnel), bouton WhatsApp, badges de réassurance, onglets, barre « Commander » fixe sur mobile |
| Autres | Panier (tiroir latéral + page), collection, recherche, blog, article, contact, 404, mot de passe |

Réglages globaux (*Personnaliser › Paramètres du thème*) : couleurs, polices, arrondis, type de panier, livraison offerte, liste des wilayas avec frais par wilaya (`Nom | domicile | bureau`), réseaux sociaux.

## À personnaliser avant le lancement

- Ajoutez vos photos (bannière, avant/après, ingrédients, avis).
- Remplacez les avis, chiffres et notes d'exemple par vos **vrais** avis et résultats.
- Bloc WhatsApp : saisissez votre numéro (format international, ex. 213555123456).
- Offres groupées : si vous les activez, créez la réduction automatique correspondante (*Réductions › Montant sur les produits*, avec une quantité minimale) pour que le prix affiché soit celui facturé.
