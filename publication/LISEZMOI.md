# Dossier de publication

Chaque nouvelle version est préparée dans `publication/[VERSION]/` (exemple : `publication/FR1.2.1.3/`) :

| Fichier | Rôle |
|---|---|
| `SwSh_patch_[VERSION].bps` (et variantes `_casual`, `_performance`, `_casual_performance`) | Patchs joints à la release |
| `release.md` | Texte de la release : Nouveautés · Rappel · Installation · Limites connues · Bugs |
| `README.md` | README mis à jour |
| `CHANGELOG.md` | Journal mis à jour |

Publier : onglet **Actions → Publier une release → Run workflow**, puis saisir la version.
La rubrique « ### Corrigé » est ajoutée automatiquement à partir des issues corrigées.
