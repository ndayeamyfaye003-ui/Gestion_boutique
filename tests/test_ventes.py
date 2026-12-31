import pytest

from src.ventes import enregistrer_vente


def test_ct07_enregistrement_vente_reussi():
    articles = [
        {"nom": "Cahier", "prix": 500, "quantite": 2},
        {"nom": "Stylo", "prix": 250, "quantite": 4},
    ]

    vente = enregistrer_vente(articles)

    assert vente["total"] == 2000
    assert len(vente["articles"]) == 2
    assert vente["articles"][0]["sous_total"] == 1000


def test_ct08_quantite_invalide_declenche_erreur():
    articles = [{"nom": "Cahier", "prix": 500, "quantite": 0}]

    with pytest.raises(ValueError, match="quantité"):
        enregistrer_vente(articles)
