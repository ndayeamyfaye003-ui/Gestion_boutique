# Plan de tests

| N° / Story | Scénario | Résultat attendu |
|---|---|---|
| CT01 / US1 | Connexion avec identifiants corrects | Accès accepté |
| CT02 / US1 | Connexion avec mot de passe faux | Accès refusé |
| CT03 / US2 | Ajout d’un produit valide | Produit créé, stock à 0 |
| CT04 / US2 | Ajout d’un produit déjà existant | Erreur, pas de doublon |
| CT05 / US3 | Entrée de 10 unités | Stock à 10 |
| CT06 / US3 | Entrée de 0, -3 ou 2,5 | Erreur |
| CT07 / US4 | Vente de 2 cahiers à 500 et 4 stylos à 250 | Total de 2 000 FCFA |
| CT08 / US4 | Vente avec quantité 0 | Erreur |
| CT09 / US4 | Vente supérieure au stock | Erreur, stock inchangé |
| CT10 / US5 | Stock égal au seuil après une vente | Alerte affichée |
| CT11 / US5 | Stock au-dessus du seuil | Aucune alerte |

# Résultats

| Cas | Résultat obtenu | Statut |
|---|---|---|
| CT01 / US1 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT02 / US1 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT03 / US2 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT04 / US2 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT05 / US3 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT06 / US3 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT07 / US4 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT08 / US4 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT09 / US4 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT10 / US5 | Conforme au résultat attendu (test automatisé) | Réussi |
| CT11 / US5 | Conforme au résultat attendu (test automatisé) | Réussi |
