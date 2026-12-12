cat > rendu_tp/Yassine/TD4/README.md <<'EOF'
# TD04 - Branches + Merge

## Objectif

Apprendre à utiliser les branches Git pour isoler
le développement d'une fonctionnalité avant son intégration.

## Fonctionnalité étudiée

Afficher les dates de la première et de la dernière
observation pour AAPL et SP500.

## Fonctions Python

    def get_first_date(prices):
        return prices[0]["date"]

    def get_last_date(prices):
        return prices[-1]["date"]

Ces fonctions permettent de récupérer les dates
à partir des observations financières.

## Création d'une branche

    git branch
    git switch -c feature/display-observation-dates

## Vérification des modifications

    git status
    git diff
    git diff --staged

## Enregistrement de la fonctionnalité

    git commit -m "feat: display first and last observation dates"

## Comparaison des branches

    git diff Yassine..feature/display-observation-dates

## Intégration de la fonctionnalité

    git switch Yassine
    git merge feature/display-observation-dates

Le workflow est adapté à la branche personnelle Yassine
pour ne pas modifier le main partagé de l'équipe.

## Vérification

    git branch --merged
    git log --oneline --graph --decorate --all
    python src/main.py

## Conflits de fusion

Un conflit apparaît lorsque Git ne peut pas combiner
automatiquement certaines modifications.

Une fusion fast-forward est également valide.

## Conclusion

Les branches permettent d'isoler les fonctionnalités
et de contrôler leur intégration dans le projet.

## Captures d'écran

Les captures des dates, des branches et du merge
sont à placer dans captures/.
EOF