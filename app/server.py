from shiny import render, reactive, req, ui
from config import SYSTEMES
from ui_components import build_sliders, get_system_features, get_plot_legend, get_equation_display
from plots import (
    plot_pendule_frottement,
    plot_masse_ressort,
    plot_logistique_continu,
    plot_salaire_anciennete,
    plot_fluctuation_prix,
    plot_carte_logistique,
)
from stability import (
    stability_pendule,
    stability_masse_ressort,
    stability_logistique,
    stability_salaire,
    stability_prix,
    stability_carte,
)


def server(input, output, session):
    """Fonction serveur principale : connecte les entrées réactives aux sorties rendues."""

    # --- Navigation ---

    @reactive.Effect
    @reactive.event(input.btn_commencer)
    def _nav_to_dashboard():
        """Navigue vers l'onglet Dashboard au clic sur le bouton de démarrage."""
        ui.update_navs("app_nav", selected="Dashboard")

    @reactive.Effect
    @reactive.event(input.btn_voir_explications)
    def _nav_to_explications():
        """Navigue vers l'onglet Explications au clic sur le bouton de théorie."""
        ui.update_navs("app_nav", selected="Explications")

    @reactive.Effect
    @reactive.event(input.btn_retour_accueil_d, input.btn_retour_accueil_e)
    def _nav_to_accueil():
        """Retourne à l'onglet Accueil depuis le dashboard ou la page d'explications."""
        ui.update_navs("app_nav", selected="Accueil")

    # --- Sorties UI ---

    @render.ui
    def system_description():
        """Affiche la description courte du système sélectionné."""
        return ui.p(SYSTEMES[input.system_choice()]["desc"], class_="text-muted small")

    @render.ui
    def system_features():
        """Affiche les badges de propriétés du système sélectionné."""
        return get_system_features(input.system_choice())

    @render.ui
    def equation_display():
        """Affiche l'équation mathématique du système sélectionné via MathJax."""
        return get_equation_display(input.system_choice())

    @render.ui
    def plot_legend():
        """Affiche la légende des couleurs et formes du graphique du système sélectionné."""
        return get_plot_legend(input.system_choice())

    @render.ui
    def dynamic_sliders():
        """Affiche les sliders de paramètres adaptés au système sélectionné."""
        return build_sliders(input.system_choice())

    # --- Graphique ---

    @render.plot
    def phase_plot():
        """Génère et affiche le portrait de phase ou le diagramme d'orbite du système sélectionné."""
        choice = input.system_choice()
        if choice == "pendule_frottement":
            req(input.beta(), input.omega0_sq())
            return plot_pendule_frottement(input.beta(), input.omega0_sq())
        if choice == "masse_ressort":
            req(input.masse(), input.amortissement(), input.raideur())
            return plot_masse_ressort(input.masse(), input.amortissement(), input.raideur())
        if choice == "logistique_continu":
            req(input.param_a())
            return plot_logistique_continu(input.param_a())
        if choice == "salaire_anciennete":
            req(input.a_facteur())
            return plot_salaire_anciennete(input.a_facteur())
        if choice == "fluctuation_prix":
            req(input.r_val(), input.k_val())
            return plot_fluctuation_prix(input.r_val(), input.k_val())
        if choice == "carte_logistique_2":
            req(input.mu())
            return plot_carte_logistique(input.mu())

    # --- Verdict de stabilité ---

    @render.ui
    def stability_conclusion():
        """Affiche le verdict de stabilité du système sélectionné selon ses paramètres courants."""
        choice = input.system_choice()
        if choice == "pendule_frottement":
            req(input.beta())
            return stability_pendule(input.beta())
        if choice == "masse_ressort":
            req(input.masse(), input.amortissement(), input.raideur())
            return stability_masse_ressort(input.masse(), input.amortissement(), input.raideur())
        if choice == "logistique_continu":
            req(input.param_a())
            return stability_logistique(input.param_a())
        if choice == "salaire_anciennete":
            req(input.a_facteur())
            return stability_salaire(input.a_facteur())
        if choice == "fluctuation_prix":
            req(input.r_val())
            return stability_prix(input.r_val())
        if choice == "carte_logistique_2":
            req(input.mu())
            return stability_carte(input.mu())
