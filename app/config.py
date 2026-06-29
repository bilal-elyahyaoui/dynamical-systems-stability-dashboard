from shiny.types import NavSetArg

# Métadonnées des 6 systèmes dynamiques : nom, type, description, paramètres et propriétés.
SYSTEMES = {
    "pendule_frottement": {
        "nom": "Pendule avec Frottement",
        "type": "continu_ordre_2_nonlin",
        "desc": "Oscillateur mécanique non-linéaire amorti",
        "params": ["beta", "omega0_sq"],
        "props": ["Ordre 2", "Non-Linéaire", "Temps Continu"]
    },
    "masse_ressort": {
        "nom": "Masse-Ressort-Amortisseur",
        "type": "continu_ordre_2_lin",
        "desc": "Oscillateur harmonique linéaire",
        "params": ["m", "c", "k"],
        "props": ["Ordre 2", "Linéaire", "Temps Continu"]
    },
    "logistique_continu": {
        "nom": "Équation Logistique (Continu)",
        "type": "continu_ordre_1",
        "desc": "Modèle de croissance de population (Verhulst)",
        "params": ["a"],
        "props": ["Ordre 1", "Non-Linéaire", "Temps Continu"]
    },
    "salaire_anciennete": {
        "nom": "Salaire & Ancienneté",
        "type": "discret_ordre_1_lin",
        "desc": "Modèle de croissance géométrique simple",
        "params": ["a_facteur"],
        "props": ["Ordre 1", "Linéaire", "Temps Discret"]
    },
    "fluctuation_prix": {
        "nom": "Fluctuation des Prix",
        "type": "discret_ordre_1_nonlin",
        "desc": "Modèle d'ajustement de marché quadratique",
        "params": ["r", "k"],
        "props": ["Ordre 1", "Non-Linéaire", "Temps Discret"]
    },
    "carte_logistique_2": {
        "nom": "Carte Logistique (Retard)",
        "type": "discret_ordre_2",
        "desc": "Système discret avec mémoire d'un pas",
        "params": ["mu"],
        "props": ["Ordre 2", "Non-Linéaire", "Temps Discret"]
    }
}

# Équations LaTeX associées à chaque système, affichées via MathJax.
EQUATIONS = {
    "pendule_frottement": r"$$ \frac{d^2\theta}{dt^2} + \beta \frac{d\theta}{dt} + \omega_0^2 \sin(\theta) = 0 $$",
    "masse_ressort":      r"$$ m \frac{d^2x}{dt^2} + c \frac{dx}{dt} + k x = 0 $$",
    "logistique_continu": r"$$ \dot{x} = a x (1 - x) $$",
    "salaire_anciennete": r"$$ S_{n+1} = a S_n $$",
    "fluctuation_prix":   r"$$ P_{n+1} = P_n (r - k P_n) $$",
    "carte_logistique_2": r"$$ x_{n+1} = \mu x_n (1 - x_{n-1}) $$",
}
