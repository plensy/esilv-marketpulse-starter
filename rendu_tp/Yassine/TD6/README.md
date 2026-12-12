cat > rendu_tp/Yassine/TD6/README.md <<'EOF'
# TD06 - Code Review

## Objectif

Comprendre l'importance de la revue de code
avant l'intégration des modifications dans un projet.

## Principe

La revue de code consiste à examiner les modifications
proposées par un autre développeur.

Elle permet d'améliorer la qualité du code,
de détecter les erreurs et de partager les connaissances.

## Étapes de la revue

1. Ouvrir la Pull Request d'un autre étudiant.
2. Lire son titre et sa description.
3. Examiner les commits et les fichiers modifiés.
4. Vérifier la cohérence des modifications.
5. Identifier les éventuels problèmes.
6. Donner un retour technique.

## Types de revue

- Comment : donner un avis ou poser une question.
- Request changes : demander une correction nécessaire.
- Approve : approuver les modifications après vérification.

## Points de contrôle

- Lisibilité du code.
- Réutilisation des fonctions.
- Cohérence des résultats.
- Traitement correct de AAPL et SP500.
- Absence de modifications inutiles.
- Fonctionnement du programme Python.

## Correction du code

Lorsqu'un problème réel est identifié, la correction
doit être effectuée sur la même branche.

Un nouveau commit permet de mettre à jour
la Pull Request existante.

Si aucun problème n'est détecté, aucune correction
supplémentaire n'est nécessaire.

## Intégration

Après une véritable revue et une approbation,
la Pull Request peut être fusionnée par l'équipe.

## Validation

    git status
    git log --oneline -5
    python src/main.py

## Conclusion

La revue de code améliore la qualité du projet
et permet de travailler efficacement en équipe.

## Validation personnelle

- Pull Request examinée : à compléter.
- Retour technique : à compléter.
- Revue reçue : à compléter.
- Statut de la fusion : à compléter.

## Captures d'écran

Les captures des commentaires, de la revue
et de son résultat sont à placer dans captures/.
EOF