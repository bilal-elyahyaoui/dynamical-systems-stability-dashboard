from shiny import ui
from config import SYSTEMES, EQUATIONS


# --- Badges de caractéristiques ---

def _get_badge_color(prop: str) -> str:
    """Retourne la classe Bootstrap de couleur appropriée pour un badge de propriété."""
    if "Linéaire" in prop:
        return "bg-success" if prop == "Linéaire" else "bg-warning text-dark"
    if "Continu" in prop:
        return "bg-primary"
    if "Discret" in prop:
        return "bg-info text-dark"
    if "Ordre" in prop:
        return "bg-dark"
    return "bg-secondary"


def get_system_features(system_id: str):
    """Retourne une rangée de badges colorés représentant les propriétés du système sélectionné."""
    props = SYSTEMES[system_id]["props"]
    badges = [
        ui.span(p, class_=f"badge {_get_badge_color(p)} me-2 fs-6")
        for p in props
    ]
    return ui.div(badges, class_="d-flex flex-wrap")


# --- Équation et légende ---

def get_equation_display(system_id: str):
    """Retourne un bloc UI avec l'équation LaTeX du système et un déclencheur MathJax."""
    return ui.div(
        ui.markdown(EQUATIONS[system_id]),
        ui.tags.script("if(window.MathJax) {MathJax.typesetPromise();}")
    )


def get_plot_legend(system_id: str):
    """Retourne la légende expliquant l'encodage visuel (couleurs/formes) du graphique du système."""
    if system_id in ("pendule_frottement", "masse_ressort"):
        return ui.div(
            ui.strong("Légende :"),
            ui.p(
                "Les couleurs (du violet au jaune) indiquent la Vitesse. "
                "Plus c'est clair/jaune, plus le mouvement est rapide.",
                class_="text-muted small"
            )
        )
    if system_id == "logistique_continu":
        return ui.div(
            ui.strong("Légende :"),
            ui.tags.span("➤ Vert ", style="color: green; font-weight: bold;"),
            ": Population en croissance. ",
            ui.tags.span("➤ Rouge ", style="color: red; font-weight: bold;"),
            ": Population en décroissance.",
            class_="small"
        )
    if system_id in ("salaire_anciennete", "fluctuation_prix"):
        return ui.div(
            ui.strong("Légende :"),
            ui.tags.span("Trait Bleu", style="color: blue; font-weight: bold;"),
            ": La règle du système (Fonction). ",
            ui.tags.span("Escalier Rouge", style="color: red; font-weight: bold;"),
            ": La trajectoire temporelle.",
            class_="small"
        )
    if system_id == "carte_logistique_2":
        return ui.div(
            ui.strong("Légende :"),
            ui.tags.span("Points Violets", style="color: purple; font-weight: bold;"),
            ": Les états successifs (orbite) du système dans le temps.",
            class_="small"
        )


# --- Constructeurs de sliders par système ---

def _build_sliders_pendule():
    """Crée les sliders pour les paramètres d'amortissement et de pulsation du pendule."""
    return ui.div(
        ui.input_slider("beta", "Amortissement (β)", 0.0, 2.0, 0.5, step=0.1),
        ui.input_slider("omega0_sq", "Pulsation propre² (ω₀²)", 1.0, 20.0, 10.0, step=1.0),
    )


def _build_sliders_masse_ressort():
    """Crée les sliders pour la masse, l'amortissement et la raideur du système masse-ressort."""
    return ui.div(
        ui.input_slider("masse", "Masse (m)", 0.5, 5.0, 1.0, step=0.1),
        ui.input_slider("amortissement", "Amortissement (c)", 0.0, 2.0, 0.2, step=0.1),
        ui.input_slider("raideur", "Raideur (k)", 1.0, 10.0, 5.0, step=0.5),
    )


def _build_sliders_logistique():
    """Crée le slider pour le taux de croissance de l'équation logistique continue."""
    return ui.div(
        ui.input_slider("param_a", "Taux de croissance (a)", -2.0, 5.0, 1.0, step=0.1),
    )


def _build_sliders_salaire():
    """Crée le slider pour le facteur d'augmentation annuelle du modèle salarial."""
    return ui.div(
        ui.input_slider("a_facteur", "Facteur d'augmentation (a)", 0.8, 1.2, 1.05, step=0.01),
        ui.p("Ex: 1.05 = +5% par an", class_="text-muted small")
    )


def _build_sliders_prix():
    """Crée les sliders pour les facteurs de croissance et de saturation du modèle de prix."""
    return ui.div(
        ui.input_slider("r_val", "Facteur de croissance (r)", 0.0, 4.0, 2.5, step=0.01),
        ui.input_slider("k_val", "Facteur de saturation (k)", 0.1, 2.0, 0.5, step=0.1),
    )


def _build_sliders_carte():
    """Crée le slider pour le taux de croissance de la carte logistique à retard."""
    return ui.div(
        ui.input_slider("mu", "Taux de croissance (μ)", 0.5, 3.0, 2.0, step=0.01),
    )


_SLIDER_BUILDERS = {
    "pendule_frottement":  _build_sliders_pendule,
    "masse_ressort":       _build_sliders_masse_ressort,
    "logistique_continu":  _build_sliders_logistique,
    "salaire_anciennete":  _build_sliders_salaire,
    "fluctuation_prix":    _build_sliders_prix,
    "carte_logistique_2":  _build_sliders_carte,
}


def build_sliders(system_id: str):
    """Dispatch vers le constructeur de sliders approprié pour le système donné."""
    return _SLIDER_BUILDERS[system_id]()
