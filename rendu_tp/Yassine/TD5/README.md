cat > rendu_tp/Yassine/TD5/README.md <<'EOF'
# TD05 - Remote Branch + Pull Request

## Objectif

Comprendre le fonctionnement des branches distantes
et la collaboration entre développeurs sur GitHub.

## Dépôt distant

Le dépôt origin correspond au dépôt partagé de l'équipe.

    git remote -v
    git remote get-url origin

## Branche locale et branche distante

Une branche locale existe dans l'environnement de travail.

Une branche distante existe sur GitHub après un push.

## Commandes Git

    git branch
    git status
    git log --oneline
    git branch -vv

La commande git push -u permet d'envoyer une branche
vers le dépôt distant et de configurer son suivi.

## Pull Request

Une Pull Request permet de proposer des modifications
avant leur intégration dans la branche principale.

Elle contient :

- Un titre explicite.
- Une description des modifications.
- Une branche source.
- Une branche de destination.
- Les commits associés.
- Les fichiers modifiés.

## Vérification des modifications

L'onglet Files changed permet de vérifier que seules
les modifications prévues sont présentes.

Le programme doit également rester fonctionnel.

    python src/main.py

## Workflow attendu

Branche locale -> Commit -> Push -> Pull Request -> Review

La Pull Request doit rester ouverte pour la revue du TD06.

## Conclusion

Les branches distantes et les Pull Requests permettent
de partager le travail et de préparer son intégration
dans un projet collaboratif.

## Validation personnelle

- Lien de la Pull Request : à compléter.
- Branche source : à compléter.
- Branche cible : à compléter.
- Statut : à compléter.

## Captures d'écran

Les captures de la Pull Request et de Files changed
sont à placer dans captures/.
EOF