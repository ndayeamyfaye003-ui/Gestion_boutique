"""Version web : python -m src.web puis http://127.0.0.1:5000"""
import secrets
from datetime import datetime

from flask import Flask, abort, flash, redirect, render_template_string, request, session, url_for

from src.auth import connecter, creer_utilisateur
from src.stock import ajouter_produit, entrer_stock, produits_en_alerte, vendre

app = Flask(__name__)
app.secret_key = secrets.token_hex()
app.config["SESSION_COOKIE_SAMESITE"] = "Strict"
utilisateurs, catalogue, ventes, entrees = {}, {}, [], []  # en mémoire

MENU = {"tableau": "Tableau de bord", "produits": "Produits",
        "stock": "Entrées en stock", "vente": "Ventes", "alertes": "Alertes"}

PAGE = """<!doctype html><html lang="fr"><meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>BoutiqueGest</title>
<style>
*{box-sizing:border-box}body{margin:0;font:16px system-ui;background:#f4f7f6;color:#14261e}
nav{position:fixed;top:0;bottom:0;width:220px;background:#0d4a38;padding:20px 12px}
nav b{display:block;color:#fff;font-size:22px;margin:0 10px 24px}
nav a{display:block;color:#d5e8e0;text-decoration:none;padding:11px 12px;border-radius:6px}
nav a.actif{background:#fff;color:#0d4a38;font-weight:600}
main{margin-left:220px;padding:24px;max-width:900px}
.connexion{margin:60px auto;max-width:360px}
.cartes{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:12px}
.carte,form,table{background:#fff;border:1px solid #d5e0db;border-radius:8px}
.carte{padding:16px}.carte strong{display:block;font-size:28px}
form{display:flex;flex-wrap:wrap;gap:12px;padding:16px;margin-bottom:20px;align-items:end}
label{display:grid;gap:4px;flex:1;min-width:150px}
input,select,button{font:inherit;padding:9px}
button{background:#0d4a38;color:#fff;border:0;border-radius:6px}
.defile{overflow-x:auto}table{width:100%;border-collapse:collapse}
td,th{padding:10px;border-bottom:1px solid #e3ebe7;text-align:left}
.msg{background:#e1f0ff;padding:12px;border-radius:6px}.bas{background:#ffedb8}
@media(max-width:650px){nav{position:static;width:auto}main{margin:0;padding:14px}}
</style>
{% macro tableau(titres, lignes) %}
{% if lignes %}<div class="defile"><table><tr>{% for t in titres %}<th>{{ t }}</th>{% endfor %}</tr>
{% for l in lignes %}<tr>{% for v in l %}<td>{{ v }}</td>{% endfor %}</tr>{% endfor %}</table></div>
{% else %}<p>Aucune donnée pour le moment.</p>{% endif %}{% endmacro %}
{% if page != "connexion" %}<nav><b>BoutiqueGest</b>
{% for cle, nom in menu.items() %}<a class="{{ 'actif' if cle == page }}" href="{{ url_for('voir', page=cle) }}">{{ nom }}</a>{% endfor %}
<a href="{{ url_for('deconnexion') }}">Se déconnecter</a></nav>{% endif %}
<main class="{{ 'connexion' if page == 'connexion' }}">
<h1>{{ menu.get(page, "BoutiqueGest") }}</h1>
{% for m in get_flashed_messages() %}<p class="msg">{{ m }}</p>{% endfor %}
{% if page == "connexion" %}
<form method="post"><label>Identifiant<input name="identifiant" required></label>
<label>Mot de passe (6 caractères min.)<input name="mdp" type="password" required></label>
<button>{{ "Se connecter" if compte else "Créer le compte" }}</button></form>
{% elif page == "tableau" %}
<p>Bonjour {{ session.user }}.</p>
<div class="cartes">
<div class="carte">Produits<strong>{{ catalogue|length }}</strong></div>
<div class="carte">Articles en stock<strong>{{ catalogue.values()|sum(attribute="quantite") }}</strong></div>
<div class="carte">Total des ventes (FCFA)<strong>{{ ventes|sum(attribute="total")|int }}</strong></div>
<div class="carte {{ 'bas' if alertes }}">Produits en stock bas<strong>{{ alertes|length }}</strong></div></div>
<h2>Dernières ventes</h2>
{{ tableau(["Heure","Produit","Quantité","Total (FCFA)"], (ventes|reverse|list)[:5]|map(attribute="ligne")|list) }}
{% elif page == "produits" %}
<form method="post"><label>Nom<input name="nom" required></label>
<label>Prix (FCFA)<input name="prix" type="number" min="0" required></label>
<label>Seuil d'alerte<input name="seuil" type="number" min="0" value="5" required></label>
<button>Ajouter le produit</button></form>
{% set l = [] %}{% for n, p in catalogue.items() %}{% set _ = l.append([n, p.prix, p.quantite, p.seuil]) %}{% endfor %}
{{ tableau(["Produit","Prix (FCFA)","Quantité","Seuil"], l) }}
{% elif page in ["stock", "vente"] %}
{% if catalogue %}<form method="post"><label>Produit<select name="nom">{% for n, p in catalogue.items() %}<option value="{{ n }}">{{ n }} (stock : {{ p.quantite }})</option>{% endfor %}</select></label>
<label>Quantité<input name="quantite" type="number" min="1" required></label>
<button>{{ "Enregistrer l'entrée" if page == "stock" else "Enregistrer la vente" }}</button></form>
{% else %}<p>Ajoutez d'abord un produit dans la rubrique Produits.</p>{% endif %}
<h2>Historique</h2>
{% if page == "stock" %}{{ tableau(["Heure","Produit","Quantité"], entrees|reverse|list) }}
{% else %}{{ tableau(["Heure","Produit","Quantité","Total (FCFA)"], ventes|reverse|map(attribute="ligne")|list) }}{% endif %}
{% elif page == "alertes" %}
<p>Produits dont le stock a atteint le seuil.</p>
{% set l = [] %}{% for n in alertes %}{% set _ = l.append([n, catalogue[n].quantite, catalogue[n].seuil]) %}{% endfor %}
{{ tableau(["Produit","Quantité restante","Seuil"], l) }}
{% endif %}</main></html>"""


def afficher(page):
    return render_template_string(
        PAGE, page=page, menu=MENU, compte=bool(utilisateurs), catalogue=catalogue,
        ventes=ventes, entrees=entrees, alertes=produits_en_alerte(catalogue))


@app.route("/", methods=["GET", "POST"])
def connexion():
    if request.method == "POST":
        nom, mdp = request.form["identifiant"], request.form["mdp"]
        try:
            if not utilisateurs:
                creer_utilisateur(utilisateurs, nom, mdp)
            if connecter(utilisateurs, nom, mdp):
                session["user"] = nom
                return redirect(url_for("voir", page="tableau"))
            flash("Identifiant ou mot de passe incorrect.")
        except ValueError as erreur:
            flash(str(erreur))
    return afficher("connexion")


@app.route("/deconnexion")
def deconnexion():
    session.clear()
    return redirect(url_for("connexion"))


@app.route("/<page>", methods=["GET", "POST"])
def voir(page):
    if page not in MENU:
        abort(404)
    if "user" not in session:
        return redirect(url_for("connexion"))
    if request.method == "POST":
        f, heure = request.form, datetime.now().strftime("%H:%M")
        try:
            if page == "produits":
                ajouter_produit(catalogue, f["nom"], int(f["prix"]), int(f["seuil"]))
                flash("Produit ajouté.")
            elif page == "stock":
                entrer_stock(catalogue, f.get("nom"), int(f["quantite"]))
                entrees.append([heure, f["nom"], int(f["quantite"])])
                flash("Entrée enregistrée.")
            elif page == "vente":
                quantite = int(f["quantite"])
                total = int(vendre(catalogue, {f.get("nom"): quantite})["total"])
                ventes.append({"total": total, "ligne": [heure, f["nom"], quantite, total]})
                flash(f"Vente enregistrée : {total} FCFA.")
        except ValueError as erreur:
            flash(str(erreur))
        return redirect(url_for("voir", page=page))
    return afficher(page)


if __name__ == "__main__":
    app.run(port=5000)
