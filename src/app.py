"""Démonstration courte pour la soutenance : python -m src.app"""
from getpass import getpass

from src.auth import connecter, creer_utilisateur
from src.stock import ajouter_produit, entrer_stock, produits_en_alerte, vendre


def main():
    utilisateurs, catalogue = {}, {}
    print("Créez le compte de démonstration.")
    identifiant = input("Identifiant : ")
    creer_utilisateur(utilisateurs, identifiant, getpass("Mot de passe (6 caractères min.) : "))
    if not connecter(utilisateurs, identifiant, getpass("Connexion, mot de passe : ")):
        print("Connexion refusée.")
        return
    ajouter_produit(catalogue, "Cahier", 500, seuil=5)
    entrer_stock(catalogue, "Cahier", 10)
    vente = vendre(catalogue, {"Cahier": 6})
    print("Total de la vente :", vente["total"], "FCFA")
    print("Stock bas :", produits_en_alerte(catalogue))


if __name__ == "__main__":
    main()
