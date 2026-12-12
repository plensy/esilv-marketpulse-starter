cat > rendu_tp/Yassine/TD3/README.md <<'EOF'
# TD03 - Git Local Workflow

## Objectif

Comprendre le fonctionnement de Git et apprendre
à conserver un historique des modifications du projet.

## Les trois espaces de Git

- Working tree : fichiers en cours de modification.
- Staging area : modifications sélectionnées pour le commit.
- Local history : historique des commits enregistrés.

## Vérification de l'identité

    git config user.name
    git config user.email

## Commandes principales

    git status
    git diff
    git add src/main.py
    git diff --staged
    git commit -m "feat: improve market summary"
    git log --oneline
    git show HEAD

## Explication des commandes

git status affiche l'état du dépôt.

git diff affiche les modifications non préparées.

git add sélectionne les modifications à enregistrer.

git diff --staged affiche les modifications préparées.

git commit enregistre les modifications dans l'historique.

git log permet de consulter les commits.

git show permet d'examiner le contenu d'un commit.

## Validation

    git status
    git log --oneline
    python src/main.py

## Conclusion

Git permet de suivre les modifications du projet,
de retrouver leur auteur et de comprendre son évolution.

Un commit doit correspondre à un travail cohérent
et posséder un message explicite.

## Captures d'écran

Les captures du statut Git et de l'historique
sont à placer dans captures/.
EOF