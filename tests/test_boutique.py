import pytest

from src.auth import connecter, creer_utilisateur
from src.stock import ajouter_produit, entrer_stock, produits_en_alerte, vendre


@pytest.fixture
def catalogue():
    c = {}
    ajouter_produit(c, "Cahier", 500, seuil=5)
    return c


@pytest.fixture
def utilisateurs():
    u = {}
    creer_utilisateur(u, "amy", "demo-123")
    return u


def test_ct01_connexion_reussie(utilisateurs):
    assert connecter(utilisateurs, "amy", "demo-123")


def test_ct02_connexion_refusee(utilisateurs):
    assert not connecter(utilisateurs, "amy", "faux-000")


def test_ct03_ajout_produit(catalogue):
    assert catalogue["Cahier"] == {"prix": 500, "quantite": 0, "seuil": 5}


def test_ct04_produit_en_double(catalogue):
    with pytest.raises(ValueError, match="existe"):
        ajouter_produit(catalogue, "Cahier", 600)


def test_ct05_entree_stock(catalogue):
    entrer_stock(catalogue, "Cahier", 10)
    assert catalogue["Cahier"]["quantite"] == 10


@pytest.mark.parametrize("quantite", [0, -3, 2.5])
def test_ct06_entree_invalide(catalogue, quantite):
    with pytest.raises(ValueError):
        entrer_stock(catalogue, "Cahier", quantite)


def test_ct09_stock_insuffisant(catalogue):
    entrer_stock(catalogue, "Cahier", 2)
    with pytest.raises(ValueError, match="insuffisant"):
        vendre(catalogue, {"Cahier": 3})
    assert catalogue["Cahier"]["quantite"] == 2


def test_ct10_alerte_au_seuil(catalogue):
    entrer_stock(catalogue, "Cahier", 8)
    vendre(catalogue, {"Cahier": 3})
    assert produits_en_alerte(catalogue) == ["Cahier"]


def test_ct11_pas_alerte_au_dessus_du_seuil(catalogue):
    entrer_stock(catalogue, "Cahier", 6)
    assert produits_en_alerte(catalogue) == []
