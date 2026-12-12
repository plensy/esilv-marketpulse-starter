cat > rendu_tp/Yassine/TD2/README.md <<'EOF'
# TD02 - Python + CSV / JSON

## Objectif

Lire et manipuler des données financières avec Python
en utilisant les listes, les dictionnaires et les fonctions.

## Lecture des fichiers

Le module json permet de charger les métadonnées.
Le module csv permet de lire les observations financières
avec csv.DictReader.

## Traitement des données

Les observations sont filtrées selon leur ticker.
Les cours sont convertis en float pour permettre
leur utilisation numérique.

## Fonctions principales

- Charger les données JSON.
- Charger les données CSV.
- Filtrer les observations par ticker.
- Récupérer le premier cours.
- Récupérer le dernier cours.
- Afficher un résumé financier réutilisable.

## Exemple de fonctions

    def get_first_close(prices):
        return float(prices[0]["close"])

    def get_last_close(prices):
        return float(prices[-1]["close"])

## Résultats attendus

Le résumé doit afficher le nom de chaque instrument,
son nombre d'observations et ses premiers et derniers cours.

Les deux séries étudiées sont AAPL et SP500.

Aucun calcul de rendement n'est nécessaire dans ce TD.

## Conclusion

L'utilisation de fonctions permet de simplifier le code
et d'éviter la répétition des traitements.

## Captures d'écran

Les captures des résultats Python sont à placer dans captures/.
EOF