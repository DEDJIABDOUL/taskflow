# Contribuer à TaskFlow

1. Ouvrez ou choisissez une Issue et assignez-la-vous.
2. Créez une branche depuis `main` : `git switch -c feature/<sujet>` ou `fix/<sujet>`.
3. Écrivez des commits au format Conventional Commits (`feat:`, `fix:`, `docs:`…).
4. Lancez `pre-commit run --all-files` et `pytest` avant de pousser.
5. Poussez la branche et ouvrez une Pull Request vers `main` en remplissant le modèle.
6. Attendez la CI verte et au moins une revue approuvée avant la fusion (squash and merge).
7. Supprimez la branche après fusion et synchronisez : `git switch main && git pull`.
