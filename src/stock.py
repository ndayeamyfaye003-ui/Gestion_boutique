"""US2, US3, US5 - Produits, entrées en stock et alerte de stock bas."""
from src.ventes import enregistrer_vente


def _entier(valeur, minimum):
    return isinstance(valeur, int) and not isinstance(valeur, bool) and valeur >= minimum


def ajouter_produit(catalogue, nom, prix, seuil=5):
    nom = nom.strip()
    if not nom:
        raise ValueError("Le nom du produit est obligatoire.")
    if nom in catalogue:
        raise ValueError("Ce produit existe déjà.")
    if prix < 0 or not _entier(seuil, 0):
        raise ValueError("Prix ou seuil invalide.")
    catalogue[nom] = {"prix": prix, "quantite": 0, "seuil": seuil}


def entrer_stock(catalogue, nom, quantite):
    if nom not in catalogue:
        raise ValueError("Produit inconnu.")
    if not _entier(quantite, 1):
        raise ValueError("La quantité doit être un entier strictement positif.")
    catalogue[nom]["quantite"] += quantite


def vendre(catalogue, panier):
    """Vend un panier {nom: quantité}. Le stock ne change que si tout est valide."""
    articles = []
    for nom, quantite in panier.items():
        if nom not in catalogue:
            raise ValueError("Produit inconnu.")
        articles.append({"nom": nom, "prix": catalogue[nom]["prix"], "quantite": quantite})
    vente = enregistrer_vente(articles)
    for nom, quantite in panier.items():
        if quantite > catalogue[nom]["quantite"]:
            raise ValueError("Stock insuffisant pour " + nom + ".")
    for nom, quantite in panier.items():
        catalogue[nom]["quantite"] -= quantite
    return vente


def produits_en_alerte(catalogue):
    """Produits dont la quantité est inférieure ou égale au seuil."""
    return [n for n, p in catalogue.items() if p["quantite"] <= p["seuil"]]
