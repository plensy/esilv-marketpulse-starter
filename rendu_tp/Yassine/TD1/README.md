cat > rendu_tp/Yassine/TD1/README.md <<'EOF'
# TD01 - Bootstrap + Linux

## Objectif

Découvrir le projet MarketPulse, comprendre la structure
du dépôt et utiliser les commandes de base de Linux.

## Présentation du projet

MarketPulse est un projet Python permettant d'analyser
un instrument financier et son benchmark.

- Instrument : AAPL (Apple Inc.)
- Benchmark : SP500 (S&P 500)
- Source : données locales CSV et JSON.

## Commandes Linux

- pwd : afficher le répertoire courant.
- ls -la : afficher les fichiers du projet.
- cd : naviguer entre les dossiers.
- cat : lire un fichier.
- head : afficher les premières lignes.
- grep : rechercher des informations.

## Vérification de l'environnement

    python --version
    git --version
    cat TEAM.md
    python src/main.py

## Données financières

Le fichier instruments.json contient les métadonnées.
Le fichier prices.csv contient les observations financières.

Le jeu de données initial contient 21 observations
pour chaque série.

## Conclusion

Ce TD permet de comprendre l'organisation du projet,
l'environnement Linux et l'exécution d'un programme Python.

## Captures d'écran

Les captures de l'exécution sont à placer dans captures/.
EOF