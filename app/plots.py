import numpy as np
import matplotlib.pyplot as plt


def _draw_cobweb(ax, f, x0: float, n_iters: int, color: str = 'r', alpha: float = 0.5):
    """Dessine un diagramme cobweb (escalier) sur ax pour la fonction itérée f à partir de x0."""
    x = x0
    for _ in range(n_iters):
        x_next = f(x)
        ax.plot([x, x], [x, x_next], color=color, alpha=alpha)
        ax.plot([x, x_next], [x_next, x_next], color=color, alpha=alpha)
        x = x_next


def plot_pendule_frottement(beta: float, omega0_sq: float):
    """Retourne un portrait de phase (streamplot) pour le pendule non-linéaire avec frottement."""
    fig, ax = plt.subplots(figsize=(6, 5))
    Y, X = np.mgrid[-4:4:100j, -2*np.pi:2*np.pi:100j]
    U = Y
    V = -beta * Y - omega0_sq * np.sin(X)
    ax.streamplot(X, Y, U, V, color=np.sqrt(U**2 + V**2), cmap='plasma', density=1.2)
    ax.set_title("Portrait de Phase (Non-Linéaire)")
    ax.set_xlabel("Angle")
    ax.set_ylabel("Vitesse Angulaire")
    ax.grid(True, alpha=0.3)
    return fig


def plot_masse_ressort(m: float, c: float, k: float):
    """Retourne un portrait de phase (streamplot) pour le système masse-ressort-amortisseur linéaire."""
    fig, ax = plt.subplots(figsize=(6, 5))
    Y, X = np.mgrid[-5:5:100j, -5:5:100j]
    U = Y
    V = -(k / m) * X - (c / m) * Y
    ax.streamplot(X, Y, U, V, color=np.sqrt(U**2 + V**2), cmap='viridis', density=1.0)
    ax.set_title("Portrait de Phase (Linéaire)")
    ax.set_xlabel("Position (x)")
    ax.set_ylabel("Vitesse (v)")
    ax.grid(True, alpha=0.3)
    return fig


def plot_logistique_continu(a: float):
    """Retourne une ligne de phase pour l'équation logistique continue avec flèches directionnelles."""
    fig, ax = plt.subplots(figsize=(6, 5))
    x = np.linspace(-0.5, 1.5, 200)
    x_dot = a * x * (1 - x)

    ax.plot(x, x_dot, 'b-', linewidth=2, label=r"$\dot{x} = ax(1-x)$")
    ax.axhline(0, color='k', linewidth=1)

    for p in [-0.25, 0.5, 1.25]:
        vitesse = a * p * (1 - p)
        if vitesse == 0:
            continue
        dx = 0.15 if vitesse > 0 else -0.15
        couleur = 'green' if vitesse > 0 else 'red'
        ax.arrow(p, 0, dx, 0, head_width=0.08, head_length=0.05,
                 fc=couleur, ec=couleur, length_includes_head=True, zorder=5)

    ax.plot(0, 0, 'ko', markersize=8)
    ax.plot(1, 0, 'ko', markersize=8)
    ax.set_title("Ligne de Phase (avec vecteurs vitesse)")
    ax.set_xlabel("Population x")
    ax.set_ylabel(r"Vitesse de croissance $\dot{x}$")
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig


def plot_salaire_anciennete(a: float):
    """Retourne un diagramme cobweb pour le modèle de croissance salariale géométrique."""
    fig, ax = plt.subplots(figsize=(6, 5))
    S_vals = np.linspace(0, 10, 100)
    ax.plot(S_vals, a * S_vals, 'b-', label=r"$S_{n+1} = a S_n$")
    ax.plot(S_vals, S_vals, 'k--', label="Diagonale")
    _draw_cobweb(ax, lambda s: a * s, x0=1.0, n_iters=10)
    ax.set_title("Évolution du Salaire (Cobweb)")
    ax.set_xlabel(r"Salaire Année $n$")
    ax.set_ylabel(r"Salaire Année $n+1$")
    ax.legend()
    ax.grid(True, alpha=0.3)
    return fig


def plot_fluctuation_prix(r: float, k: float):
    """Retourne un diagramme cobweb pour le modèle d'ajustement quadratique des prix."""
    fig, ax = plt.subplots(figsize=(6, 5))
    f = lambda P: P * (r - k * P)
    P_vals = np.linspace(0, max(r / k + 0.5, 3), 200)
    ax.plot(P_vals, f(P_vals), 'b-')
    ax.plot(P_vals, P_vals, 'k--')
    _draw_cobweb(ax, f, x0=0.1, n_iters=50, alpha=0.4)
    ax.set_title("Fluctuations (Cobweb)")
    ax.set_xlabel(r"Prix actuel $P_n$")
    ax.set_ylabel(r"Prix futur $P_{n+1}$")
    ax.grid(True, alpha=0.3)
    return fig


def plot_carte_logistique(mu: float):
    """Retourne un scatter plot de l'orbite de la carte logistique à retard, après régime transitoire."""
    fig, ax = plt.subplots(figsize=(6, 5))
    x_prev, x_curr = 0.5, 0.51
    x_hist, y_hist = [], []
    for i in range(1000):
        x_next = mu * x_curr * (1 - x_prev)
        if i > 100:
            x_hist.append(x_next)
            y_hist.append(x_curr)
        x_prev = x_curr
        x_curr = x_next
    ax.scatter(y_hist, x_hist, s=2, c='purple', alpha=0.6)
    ax.set_title(f"Orbite (µ={mu})")
    ax.set_xlabel(r"Passé $x_{n-1}$")
    ax.set_ylabel(r"Présent $x_n$")
    ax.grid(True, alpha=0.3)
    return fig
