# Projet Modélisation & Simulation — Analyse de la Stabilité des Systèmes Dynamiques

Bilal El Yahyaoui

## Description

Dashboard web interactif permettant d'explorer et d'analyser la stabilité de **6 systèmes dynamiques**, répartis en deux grandes familles :

**Systèmes continus** (équations différentielles) :
- Pendule avec Frottement — oscillateur mécanique non-linéaire amorti
- Masse-Ressort-Amortisseur — oscillateur harmonique linéaire
- Équation Logistique (Verhulst) — modèle de croissance de population

**Systèmes discrets** (suites récurrentes) :
- Salaire & Ancienneté — modèle de croissance géométrique
- Fluctuation des Prix — modèle d'ajustement de marché quadratique
- Carte Logistique (Retard) — système avec mémoire pouvant générer du chaos

Pour chaque système, l'application affiche en temps réel :
- L'équation mathématique rendue en LaTeX (via MathJax)
- Le portrait de phase ou le diagramme cobweb selon le type de système
- Une analyse de stabilité automatique (stable, instable, neutre/chaos)

Une page **Théorie** intégrée explique de façon pédagogique les concepts clés : systèmes continus vs discrets, linéarité, ordre, valeurs propres et lecture des graphiques.

**Stack technique :** Python · Shiny for Python · NumPy · Matplotlib · MathJax

## Prérequis

- **Python 3.8 ou supérieur**

## Execution du projet

Installer les bibliothèques nécessaires en exécutant la commande suivante

`pip install shiny numpy matplotlib`

Une fois les bibliothèques installées, vous pouvez lancer le serveur local pour voir l'application.

Dans votre terminal, exécutez :

`shiny run app.py --reload`

- L'option --reload permet de recharger automatiquement l'application si vous modifiez le code source.

- Copier le lien local qui s'affiche dans le terminal (généralement http://127.0.0.1:8000) et le coller dans votre navigateur pour lancer le Dashboard.

⚠️ Assurez-vous d'avoir une connexion internet active lors du premier lancement, car l'application charge la bibliothèque MathJax via un CDN pour afficher les formules mathématiques.
