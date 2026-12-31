"""US1 - Connexion (mots de passe jamais conservés en clair)."""
import hashlib
import hmac
import os


def _empreinte(mot_de_passe, sel):
    return hashlib.pbkdf2_hmac("sha256", mot_de_passe.encode(), sel, 100_000)


def creer_utilisateur(utilisateurs, identifiant, mot_de_passe):
    """Ajoute un utilisateur au dictionnaire fourni."""
    if not identifiant.strip() or len(mot_de_passe) < 6:
        raise ValueError("Identifiant obligatoire et mot de passe d'au moins 6 caractères.")
    if identifiant in utilisateurs:
        raise ValueError("Cet identifiant existe déjà.")
    sel = os.urandom(16)
    utilisateurs[identifiant] = (sel, _empreinte(mot_de_passe, sel))


def connecter(utilisateurs, identifiant, mot_de_passe):
    """Retourne True si le couple identifiant / mot de passe est correct."""
    if identifiant not in utilisateurs:
        return False
    sel, attendu = utilisateurs[identifiant]
    return hmac.compare_digest(attendu, _empreinte(mot_de_passe, sel))
