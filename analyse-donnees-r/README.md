# Analyse exploratoire des décès lors d’interventions policières aux États-Unis

Projet collectif de Ryan Toukourou et Ugo Rodrigues (licence MIASHS, UVSQ).

L’étude explore les associations entre caractéristiques sociodémographiques et circonstances des décès recensés dans le fichier `police_killings.csv`. Le script regroupe les âges, les catégories d’armes et les niveaux de revenu du secteur. Il combine statistiques descriptives, tableaux croisés, tests du χ², V de Cramér et analyse des correspondances multiples pondérée avec FactoMineR. L’État et la cause du décès sont traités comme variables illustratives dans l’ACM.

Les résultats portent sur les incidents recensés. Pour estimer un risque de décès par groupe, il faudrait des données sur les populations exposées et sur la fréquence des interactions avec les forces de l’ordre. Le revenu du secteur est une mesure contextuelle.

- [Rapport du projet](rapport.pdf)
- [Dépôt d’origine avec le script R et le CSV](https://github.com/uvsq22204654/Projet-Collectif-R-/tree/3d7a608fcb96aa59a6135b7264175754cb02ece4)

Pour explorer les résultats, ouvrir le dépôt d’origine dans RStudio, placer le répertoire de travail dans le dossier contenant le CSV et exécuter `code.R`. Installer au préalable les dépendances suivantes dans R.

```r
install.packages(c("FactoMineR", "explor", "dplyr", "stringr",
                   "gtsummary", "questionr", "kableExtra"))
```
