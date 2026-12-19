# Parcours ML, le jeu

Une carte de neuf niveaux pour suivre le parcours « Python, ML et deep learning par projets ». Chaque niveau est un projet : on y lit l'énoncé et on coche ses étapes (lire l'énoncé, explorer les données, faire passer les tests, gagner le duel, écrire le rapport). Chaque étape rapporte 100 XP, chaque niveau réussi 200 XP de plus et ouvre le suivant.

Adresse : https://baptistecaille.github.io/parcours-ml-jeu/

La progression est enregistrée dans le navigateur, sur l'appareil utilisé. Changer de navigateur ou effacer ses données repart de zéro.

## Mettre à jour les énoncés

Les énoncés viennent du dépôt privé du parcours. Seuls les fichiers `enonce.md` sont lus : les corrigés n'arrivent jamais ici.

```bash
pip install -r requirements-build.txt
python tools/build_levels.py ../parcours-ml/projets site/levels.json
```

Puis commiter `site/levels.json` : le site se republie tout seul.

## Tests

```bash
python -m pytest -q              # construction des niveaux
node --test tests/*.test.mjs     # logique de progression
node tests/smoke.mjs             # parcours complet dans un navigateur (Playwright)
```
