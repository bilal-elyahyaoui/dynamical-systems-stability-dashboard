from shiny import ui
from shiny.types import NavSetArg
from config import SYSTEMES


# --- Page Accueil ---

def page_accueil() -> NavSetArg:
    """Construit la page d'accueil avec les boutons de navigation vers le dashboard et la théorie."""
    return ui.nav_panel(
        "Accueil",
        ui.div(
            {"style": "text-align: center; padding: 50px;"},
            ui.h2("Analyse de la Stabilité", class_="text-primary"),
            ui.br(),
            ui.p("Exploration interactive de 6 systèmes dynamiques majeurs.", class_="lead"),
            ui.br(),
            ui.div(
                ui.input_action_button("btn_commencer", "Lancer le Dashboard", class_="btn-lg btn-success"),
                ui.input_action_button("btn_voir_explications", "Comprendre la Théorie", class_="btn-lg btn-secondary ms-3"),
                style="display: flex; justify-content: center;"
            )
        )
    )


# --- Page Dashboard ---

def _dashboard_left_column():
    """Retourne la colonne gauche du dashboard : caractéristiques, équation et paramètres."""
    return ui.div(
        ui.card(
            ui.card_header("0. Caractéristiques"),
            ui.output_ui("system_features"),
            height="auto",
            class_="mb-3"
        ),
        ui.card(
            ui.card_header("1. Équations du Modèle"),
            ui.output_ui("equation_display"),
            height="150px"
        ),
        ui.br(),
        ui.card(
            ui.card_header("2. Paramètres de Contrôle"),
            ui.output_ui("dynamic_sliders"),
            height="400px",
            style="overflow-y: auto;"
        )
    )


def _dashboard_right_column():
    """Retourne la colonne droite du dashboard : portrait de phase et analyse de stabilité."""
    return ui.div(
        ui.card(
            ui.card_header("3. Espace des Phases / Orbites"),
            ui.output_plot("phase_plot"),
            ui.hr(),
            ui.output_ui("plot_legend"),
            height="600px"
        ),
        ui.br(),
        ui.card(
            ui.card_header("4. Analyse de Stabilité"),
            ui.output_ui("stability_conclusion"),
            height="180px"
        )
    )


def page_dashboard() -> NavSetArg:
    """Construit la page dashboard avec la barre latérale de sélection et la zone d'analyse."""
    choices = {k: v["nom"] for k, v in SYSTEMES.items()}
    return ui.nav_panel(
        "Dashboard",
        ui.layout_sidebar(
            ui.sidebar(
                ui.h4("Système Dynamique"),
                ui.input_select("system_choice", "Sélectionner un système :", choices),
                ui.hr(),
                ui.output_ui("system_description"),
                class_="bg-light"
            ),
            ui.div(
                ui.input_action_button("btn_retour_accueil_d", "← Accueil", class_="btn-xs btn-light mb-3"),
                ui.layout_columns(
                    _dashboard_left_column(),
                    _dashboard_right_column(),
                    col_widths=[5, 7]
                )
            )
        )
    )


# --- Page Explications ---

def _section_vocabulaire():
    """Retourne la section vocabulaire de base : définition d'un système dynamique et types de stabilité."""
    return ui.card(
        ui.card_header("1. Le Vocabulaire de Base", class_="bg-primary text-white"),
        ui.layout_columns(
            ui.div(
                ui.h4("Système Dynamique"),
                ui.p("La stabilité des systèmes dynamiques décrit sa capacité à revenir à un état d'équilibre après avoir subit une perturbation."),
                ui.tags.blockquote("Ex: La météo, le mouvement des planètes, un compte en banque.", class_="blockquote-footer"),
                class_="p-3 bg-light rounded"
            ),
            ui.div(
                ui.h4("La Stabilité"),
                ui.p("C'est la résistance au changement."),
                ui.tags.ul(
                    ui.tags.li(ui.strong("Stable (Attracteur)"), ": Si on pousse un peu le système, il revient à sa position initiale (comme une bille au fond d'un bol)."),
                    ui.tags.li(ui.strong("Instable (Répulseur)"), ": Si on le pousse un peu, il s'éloigne de plus en plus (comme une bille au sommet d'un dôme)."),
                    ui.tags.li(ui.strong("Neutre (Équilibre)"), ": Si on le pousse, il reste à sa nouvelle position ou oscille indéfiniment sans s'éloigner ni revenir (comme une bille sur une table parfaitement plate)."),
                ),
                class_="p-3 bg-light rounded"
            ),
            col_widths=[6, 6]
        ),
        class_="mb-4 shadow-sm"
    )


def _section_caracteristiques():
    """Retourne la section des 3 caractéristiques clés : continu/discret, linéaire/non-linéaire, ordre."""
    return ui.layout_columns(
        ui.card(
            ui.card_header("Continu ou Discret ?"),
            ui.p(ui.strong("Continu (t)"), ": Le temps coule comme une rivière. Les changements sont progressifs. On utilise des équations différentielles (dérivées)."),
            ui.p(ui.strong("Discret (n)"), ": Le temps saute par étapes (Jour 1, Jour 2...). On utilise des suites récurrentes."),
        ),
        ui.card(
            ui.card_header("Linéaire ou Non-Linéaire ?"),
            ui.p(ui.strong("Linéaire"), ": Simple. Si on double la cause, on double l'effet. Pas de chaos possible."),
            ui.p(ui.strong("Non-Linéaire"), ": Complexe. Des termes comme x², sin(x), xy apparaissent. C'est là que le Chaos peut naître !"),
        ),
        ui.card(
            ui.card_header("Quel Ordre ?"),
            ui.p(ui.strong("Ordre 1"), ": Une seule variable suffit (ex: Population)."),
            ui.p(ui.strong("Ordre 2"), ": Il faut deux variables (ex: Position ET Vitesse) ou la mémoire du passé."),
        ),
        col_widths=[4, 4, 4],
        class_="mb-4"
    )


def _section_outils_mathematiques():
    """Retourne la section des outils mathématiques : analyse par valeurs propres pour continus et discrets."""
    return ui.card(
        ui.card_header("3. La Boîte à Outils Mathématique", class_="bg-success text-white"),
        ui.layout_columns(
            ui.div(
                ui.h4("Pour les Systèmes Continus"),
                ui.p("On regarde les ", ui.strong("Valeurs Propres (λ)"), " de la matrice."),
                ui.tags.ul(
                    ui.tags.li("Si Re(λ) < 0 : Revient à sa place ➔ ", ui.span("STABLE", class_="text-success")),
                    ui.tags.li("Si Re(λ) > 0 : S'éloigne du point initiale ➔ ", ui.span("INSTABLE", class_="text-danger")),
                    ui.tags.li("Si Re(λ) = 0 : Conservation ➔ ", ui.span("NEUTRE (Cycles)", class_="text-warning")),
                ),
                class_="p-3 border-end"
            ),
            ui.div(
                ui.h4("Pour les Systèmes Discrets"),
                ui.p("On regarde aussi les Valeurs Propres, mais leur ", ui.strong("Taille (Module)"), "."),
                ui.tags.ul(
                    ui.tags.li("Si |λ| < 1 : Ça rétrécit à chaque étape ➔ ", ui.span("STABLE", class_="text-success")),
                    ui.tags.li("Si |λ| > 1 : Ça grandit à chaque étape ➔ ", ui.span("INSTABLE", class_="text-danger")),
                ),
                class_="p-3"
            ),
            col_widths=[6, 6]
        ),
        class_="mb-4 shadow-sm"
    )


def _section_lecture_graphique():
    """Retourne la section d'aide à la lecture des graphiques : portrait de phase, cobweb, scatter."""
    return ui.card(
        ui.card_header("4. Comment lire les graphiques ?", class_="bg-info text-white"),
        ui.layout_columns(
            ui.div(
                ui.h5("Portrait de Phase (Continu)"),
                ui.p("Suivez les flèches !"),
                ui.tags.ul(
                    ui.tags.li("Spirale vers l'intérieur : Stable"),
                    ui.tags.li("Spirale vers l'extérieur : Instable"),
                    ui.tags.li("Cercles fermés : Neutre"),
                )
            ),
            ui.div(
                ui.h5("Cobweb Plot (Discret)"),
                ui.p("Suivez l'escalier !"),
                ui.tags.ul(
                    ui.tags.li("L'escalier rentre vers le centre : Stable"),
                    ui.tags.li("L'escalier part vers l'infini : Instable"),
                    ui.tags.li("L'escalier forme un carré fermé : Cycle"),
                )
            ),
            ui.div(
                ui.h5("Scatter Plot (Discret)"),
                ui.p("Observez les points !"),
                ui.tags.ul(
                    ui.tags.li("Un seul point : Équilibre"),
                    ui.tags.li("Quelques points distincts : Cycle"),
                    ui.tags.li("Nuage de points : Chaos"),
                )
            ),
            col_widths=[4, 4, 4]
        ),
        class_="mb-4"
    )


def _section_scenarios():
    """Retourne les 6 cartes de scénarios avec une explication accessible de chaque système."""
    return ui.layout_columns(
        ui.card(
            ui.card_header("Pendule (Frottement)"),
            ui.p("C'est une balançoire. À cause de l'air (frottement), elle finit toujours par s'arrêter en bas (point stable).")
        ),
        ui.card(
            ui.card_header("Masse-Ressort"),
            ui.p("Comme les amortisseurs de votre voiture. Ils absorbent l'énergie des nids-de-poule pour que la voiture ne rebondisse pas éternellement.")
        ),
        ui.card(
            ui.card_header("Logistique (Continu)"),
            ui.p("Une population (ex: des lapins) qui se multiplie. Quand il n'y a plus assez d'herbe, la population arrête de grandir et se stabilise.")
        ),
        ui.card(
            ui.card_header("Salaire (Ancienneté)"),
            ui.p("Une augmentation annuelle fixe (ex: +3%/an). C'est simple et prévisible : votre salaire grandit un peu plus chaque année.")
        ),
        ui.card(
            ui.card_header("Prix (Fluctuation)"),
            ui.p("Loi de l'offre et la demande. Si le prix est trop haut, personne n'achète, il baisse. S'il est trop bas, tout le monde achète, il monte.")
        ),
        ui.card(
            ui.card_header("Carte Logistique (Retard)"),
            ui.p("Comme les lapins, mais la surpopulation d'aujourd'hui tue les bébés de demain. Ce délai crée des cycles bizarres ou du chaos.")
        ),
        col_widths=[4, 4, 4]
    )


def page_explications() -> NavSetArg:
    """Construit la page théorique avec cinq sections pédagogiques sur les systèmes dynamiques."""
    return ui.nav_panel(
        "Explications",
        ui.div(
            {"style": "padding: 30px; max-width: 1200px; margin: 0 auto;"},
            ui.input_action_button("btn_retour_accueil_e", "← Retour à l'Accueil", class_="btn-sm btn-outline-primary mb-4"),
            ui.h1("🎓 Comprendre la Dynamique", class_="display-4 text-center mb-5"),
            _section_vocabulaire(),
            ui.h3("2. Les 3 Caractéristiques à prendre en compte", class_="text-center mb-4"),
            _section_caracteristiques(),
            _section_outils_mathematiques(),
            _section_lecture_graphique(),
            ui.h3("5. Les 6 Scénarios expliqués simplement", class_="text-center mb-4"),
            _section_scenarios(),
        )
    )


# --- UI principale ---

app_ui = ui.page_fluid(
    ui.head_content(
        ui.tags.script("""
            window.MathJax = {
                tex: {
                    inlineMath: [['$', '$'], ['\\\\(', '\\\\)']],
                    displayMath: [['$$', '$$'], ['\\\\[', '\\\\]']],
                    processEscapes: true
                },
                svg: {
                    fontCache: 'global'
                }
            };
        """),
        ui.tags.script(src="https://cdn.jsdelivr.net/npm/mathjax@3/es5/tex-mml-chtml.js")
    ),
    ui.navset_tab(
        page_accueil(),
        page_dashboard(),
        page_explications(),
        id="app_nav",
        header=ui.div({"style": "display: none;"})
    )
)
