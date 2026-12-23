# Analyse exploratoire et ACP du jeu de données Iris

**Ryan TOUKOUROU** · Master 1 Ingénierie Statistique, Actuariat et Data Science (ISADS) — Université Paris-Saclay

Ce projet de statistique appliquée explore les relations entre les caractéristiques morphologiques des iris et leurs espèces, puis utilise l'analyse en composantes principales (ACP) pour synthétiser l'information de quatre variables quantitatives en deux dimensions.

[Consulter le notebook complet (code, résultats et interprétations)](notebooks/acp_iris.ipynb)

## Données

Le jeu de données Iris contient 150 observations, quatre mesures quantitatives (longueur et largeur des sépales et des pétales, en cm) et trois espèces : Setosa, Versicolor et Virginica (50 observations chacune). Aucune valeur n'est manquante.

Le fichier [iris.csv](data/iris.csv) est dérivé de la version fournie par `sklearn.datasets.load_iris`, avec des noms de colonnes adaptés au projet. La variable qualitative `species` sert uniquement à l'interprétation de l'ACP ; elle n'entre pas dans le calcul des axes.

## Démarche

1. **Analyse exploratoire** : statistiques descriptives, histogrammes, boxplots, répartition des classes, matrice de corrélation de Pearson et graphiques bivariés.
2. **Tests statistiques** : Shapiro-Wilk pour la normalité marginale et Kruskal-Wallis pour comparer les distributions entre espèces, avec correction de Bonferroni pour les quatre comparaisons globales.
3. **Réduction de dimension** : centrage-réduction des variables, ACP normée, comparaison avec l'ACP non normée.
4. **Interprétation** : variance expliquée, contributions des variables et des individus, cos², cercle des corrélations et projection des observations.

La contribution de l’individu `i` à l’axe `k` est calculée selon la convention de variance de scikit-learn : `100 × F_ik² / ((n - 1) × λ_k)`. Pour chaque axe, la somme des contributions est vérifiée numériquement et vaut 100 %.

## Résultats principaux

| Composante | Variance expliquée (ACP normée) | Variance cumulée |
| --- | ---: | ---: |
| PC1 | 72,96 % | 72,96 % |
| PC2 | 22,85 % | 95,81 % |
| PC3 | 3,67 % | 99,48 % |
| PC4 | 0,52 % | 100,00 % |

**Deux composantes principales suffisent à restituer 95,81 % de la variance totale** de l'ACP normée, contre 97,77 % en ACP non normée. On privilégie l'ACP normée pour attribuer un poids initial égal aux variables.

![Variance expliquée par les composantes](figures/variance_expliquee.png)

### Interprétation et visualisation

- PC1 est surtout structurée par la longueur et la largeur des pétales (contributions respectives de 33,69 % et 31,91 %) et la longueur des sépales (27,15 %).
- PC2 est principalement portée par la largeur des sépales (85,25 %).
- Les quatre tests de Kruskal-Wallis rejettent l'égalité des distributions entre espèces au seuil de 5 %, même après correction de Bonferroni. Cela ne démontre pas une différence entre toutes les paires d'espèces.
- La projection met en évidence une séparation nette de Setosa et un chevauchement partiel entre Versicolor et Virginica.

![Projection des individus dans le plan principal](figures/projection_individus.png)

![Cercle des corrélations des variables](figures/cercle_correlations.png)

[Voir la matrice de corrélation de Pearson](figures/correlations.png)

## Reproduire l'analyse

Prérequis : Python 3.11 ou 3.12. Depuis le terminal, se placer dans le dossier `acp-iris` :

```bash
python -m venv .venv
```

Activer l'environnement :

- Windows (PowerShell) : `.venv\Scripts\Activate.ps1`
- macOS / Linux : `source .venv/bin/activate`

```bash
python -m pip install -r requirements.txt
python -m jupyter notebook notebooks/acp_iris.ipynb
```

Avec VS Code, ouvrir le dossier du projet et le notebook, sélectionner l'environnement `.venv` comme noyau et cliquer sur **Run All**. Le jeu de données est inclus et les figures sont régénérées localement.

## Organisation

```text
acp-iris/
├── README.md
├── requirements.txt
├── .gitignore
├── data/
│   └── iris.csv
├── figures/
│   ├── correlations.png
│   ├── variance_expliquee.png
│   ├── cercle_correlations.png
│   └── projection_individus.png
└── notebooks/
    └── acp_iris.ipynb
```

## Outils et compétences

Python · pandas · NumPy · SciPy · scikit-learn · Matplotlib · Seaborn · Jupyter

Analyse exploratoire, tests non paramétriques, prétraitement, réduction de dimension et interprétation statistique.

## Limites et perspectives

L'ACP est une méthode linéaire non supervisée : le pourcentage de variance expliquée ne mesure pas la performance prédictive. Pour prolonger le projet, on pourrait comparer les performances de KNN, SVM ou régression logistique, avec et sans ACP, sur des données de test ou par validation croisée. La standardisation et l'ACP devront alors être ajustées uniquement sur les données d'entraînement.

## Référence

- [Jeu de données Iris — UCI Machine Learning Repository](https://archive.ics.uci.edu/dataset/53/iris)
- [Jeu de données Iris — scikit-learn](https://scikit-learn.org/stable/modules/generated/sklearn.datasets.load_iris.html)
