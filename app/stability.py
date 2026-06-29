from shiny import ui


def stability_pendule(beta: float):
    """Retourne le verdict de stabilité pour le pendule selon le signe du coefficient de frottement."""
    if beta > 0:
        return ui.div(ui.h4("✅ Stable", class_="text-success"), ui.p("Attracteur (Frottement)."))
    if beta == 0:
        return ui.div(ui.h4("⚠️ Neutre", class_="text-warning"), ui.p("Centre."))
    return ui.div(ui.h4("❌ Instable", class_="text-danger"))


def stability_masse_ressort(m: float, c: float, k: float):
    """Retourne le verdict de stabilité pour le système masse-ressort selon le signe de l'amortissement."""
    if c > 0:
        delta = (c / m) ** 2 - 4 * (k / m)
        detail = "Oscillations Amorties" if delta < 0 else "Amortissement Critique"
        return ui.div(ui.h4("✅ Stable Asymptotiquement", class_="text-success"), ui.p(detail))
    if c == 0:
        return ui.div(
            ui.h4("⚠️ Stable (Marginalement)", class_="text-warning"),
            ui.p("Oscillations Pures (Centre)")
        )
    return ui.div(ui.h4("❌ Instable", class_="text-danger"), ui.p("Amplitude divergente"))


def stability_logistique(a: float):
    """Retourne le verdict de stabilité pour l'équation logistique selon le taux de croissance."""
    if a > 0:
        return ui.div(ui.h4("✅ Stable (K=1)", class_="text-success"))
    return ui.div(ui.h4("❌ Instable", class_="text-danger"))


def stability_salaire(a: float):
    """Retourne le verdict de stabilité pour le modèle salarial selon le facteur de croissance."""
    if abs(a) < 1:
        return ui.div(ui.h4("📉 Convergent (Vers 0)", class_="text-muted"), ui.p("Le salaire diminue."))
    if a == 1:
        return ui.div(ui.h4("⏸️ Constant", class_="text-warning"), ui.p("Salaire fixe."))
    return ui.div(ui.h4("📈 Divergent (Croissance)", class_="text-success"), ui.p("Croissance exponentielle."))


def stability_prix(r: float):
    """Retourne le verdict de stabilité pour le modèle de prix selon le facteur de croissance r."""
    if 1 < r < 3:
        return ui.div(ui.h4("✅ Stable", class_="text-success"))
    return ui.div(ui.h4("💥 Instable/Chaos", class_="text-danger"))


def stability_carte(mu: float):
    """Retourne le verdict de stabilité pour la carte logistique à retard selon la valeur de mu."""
    if mu < 2.0:
        return ui.div(ui.h4("✅ Stable", class_="text-success"))
    return ui.div(ui.h4("🌀 Cycle/Chaos", class_="text-warning"))
