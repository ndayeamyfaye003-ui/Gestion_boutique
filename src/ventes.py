"""Fonctions de gestion des ventes de BoutiqueGest."""


def enregistrer_vente(articles):
    """Valide les articles d'une vente et calcule son montant total.

    Chaque article doit être un dictionnaire contenant : nom, prix et quantite.
    Le prix doit être un nombre positif ou nul et la quantité un entier positif.
    Retourne un dictionnaire contenant les articles et le total de la vente.
    """
    if not isinstance(articles, list) or not articles:
        raise ValueError("La vente doit contenir au moins un article.")

    total = 0.0
    articles_valides = []

    for article in articles:
        if not isinstance(article, dict):
            raise ValueError("Chaque article doit être un dictionnaire.")

        if not all(cle in article for cle in ("nom", "prix", "quantite")):
            raise ValueError("Chaque article doit contenir nom, prix et quantite.")

        nom = article["nom"]
        prix = article["prix"]
        quantite = article["quantite"]

        if not isinstance(nom, str) or not nom.strip():
            raise ValueError("Le nom de l'article est obligatoire.")
        if isinstance(prix, bool) or not isinstance(prix, (int, float)) or prix < 0:
            raise ValueError("Le prix doit être un nombre positif ou nul.")
        if isinstance(quantite, bool) or not isinstance(quantite, int) or quantite <= 0:
            raise ValueError("La quantité doit être un entier strictement positif.")

        sous_total = prix * quantite
        total += sous_total
        articles_valides.append({
            "nom": nom.strip(),
            "prix": prix,
            "quantite": quantite,
            "sous_total": sous_total,
        })

    return {"articles": articles_valides, "total": total}
