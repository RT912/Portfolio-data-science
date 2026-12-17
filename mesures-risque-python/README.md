# Estimation de la VaR et de la CTE

Projet collectif de L3 MIASHS (UVSQ, 2025–2026), réalisé par Anziza Mohamed, Ugo Rodrigues et Ryan Toukourou, sous la supervision d’Agnès Grimaud.

La **Value at Risk (VaR)** mesure un seuil de perte à un niveau de confiance donné. Pour une loi continue, la **Conditional Tail Expectation (CTE)** mesure la perte moyenne au-delà de ce seuil. Le projet compare des estimateurs paramétriques et empiriques et étudie leur comportement par simulation. Sur les sinistres automobiles français du jeu de données `freMTPL2sev`, les trois méthodes empiriques du rapport donnent une VaR à 95 % proche de **4 862 €**.

- [Rapport complet et code Python en annexe](rapport.pdf)
- [Simulation Python](simulation.py), adaptation autonome du cas normal du rapport avec une graine fixée. Elle compare la VaR empirique et la VaR sous hypothèse normale, puis illustre l’estimation de la CTE par la moyenne des pertes au-dessus de la VaR empirique.

Depuis le dossier du projet, dans un environnement Python 3, exécuter les commandes suivantes. La simulation affiche les résultats dans le terminal et enregistre le graphique dans `simulation.png`.

```bash
python -m pip install -r requirements.txt
python simulation.py
```
