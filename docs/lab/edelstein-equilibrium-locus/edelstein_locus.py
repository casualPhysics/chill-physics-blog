"""Locus of equilibria of Edelstein's network, for 'On Chemical Networks' (Feinberg Fig. 5.3 redrawn to scale).
A <-> 2A (k1 = 8.5, k-1 = 1), A + B <-> C <-> B (k2 = k-2 = k3 = 1, k-3 = 0.2).
Setting all three rates to zero and solving the two linear equations for (b, c) at fixed a gives the
curve a -> (a, b(a), c(a)); it is real and positive for 0.2 < a < 8.5. Compatibility classes are the
planes b + c = T; the equilibria of a class are the points where the curve pierces the plane.
Left: the curve and the plane T = 30 in 3D. Right: T(a) = b(a) + c(a), so the class T = 30 cuts it three times.
Writes edelstein-locus.png."""
import os
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
from diagram_style import sketch, PALETTE

CLEAN = dict(path_effects=[])
k1, km1, k2, km2, k3, km3 = 8.5, 1.0, 1.0, 1.0, 1.0, 0.2
T = 30.0
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..")

def locus(a):
    P = k1 * a - km1 * a * a                  # net autocatalytic production of A
    det = k2 * k3 * a - km2 * km3
    return P * (k3 + km2) / det, P * (k2 * a + km3) / det

a = np.linspace(0.33, 8.5, 1200)
b, c = locus(a)
Tofa = b + c
eq_a = np.array([1.0, 1.639, 3.661])          # roots of T(a) = 30 (from edelstein_bistable.py)
eq_b, eq_c = locus(eq_a)
STAB = (True, False, True)

def marker(ax, st):
    return dict(ms=11, mfc=(PALETTE["work"] if st else "white"),
                mec=(PALETTE["work"] if st else PALETTE["ink"]), mew=2, zorder=20, **CLEAN)

with sketch(scale=0.6, length=100, randomness=2):
    fig = plt.figure(figsize=(14, 6.2))
    # ---- left: 3D curve and the plane b + c = T
    ax = fig.add_subplot(1, 2, 1, projection="3d")
    ax.computed_zorder = False
    ax.xaxis.pane.fill = ax.yaxis.pane.fill = ax.zaxis.pane.fill = False
    ax.grid(False)
    A0, A1, BC = 0.0, 9.0, 45.0
    quad = [(A0, 0, T), (A1, 0, T), (A1, T, 0), (A0, T, 0)]
    ax.add_collection3d(Poly3DCollection([quad], facecolor=PALETTE["cold"], alpha=0.18,
                                         edgecolor=PALETTE["cold"], lw=1.5))
    ax.text(A1 * 0.55, 1.0, T + 2.5, "class  $c_B + c_C = 30$", color=PALETTE["cold"], fontsize=12)
    keep = b <= BC
    ax.plot(a[keep], b[keep], c[keep], color=PALETTE["hot"], lw=3, zorder=10, **CLEAN)
    ax.text(0.6, 40, 20, "locus of\nequilibria", color=PALETTE["hot"], fontsize=13, zorder=12)
    for x, y, z, st in zip(eq_a, eq_b, eq_c, STAB):
        ax.plot([x], [y], [z], "o", **marker(ax, st))
    ax.plot([0], [0], [0], "o", ms=7, color=PALETTE["ink"], zorder=20, **CLEAN)
    ax.set_xlim(A0, A1); ax.set_ylim(0, BC); ax.set_zlim(0, BC)
    ax.set_xlabel("$c_A$", fontsize=14); ax.set_ylabel("$c_B$", fontsize=14); ax.set_zlabel("$c_C$", fontsize=14)
    ax.view_init(elev=22, azim=-128)
    # ---- right: fold the curve onto the conserved quantity
    ax2 = fig.add_subplot(1, 2, 2)
    ax2.plot(a, Tofa, color=PALETTE["hot"], lw=3, **CLEAN)
    ax2.axhline(T, color=PALETTE["cold"], lw=2, ls="--", **CLEAN)
    ax2.text(5.0, T + 1.3, "class  $c_B + c_C = T = 30$", color=PALETTE["cold"], fontsize=12)
    for x, st in zip(eq_a, STAB):
        ax2.plot([x], [T], "o", **marker(ax2, st))
    ax2.text(0.45, 44, "$T(a) = b(a) + c(a)$\nalong the locus", color=PALETTE["hot"], fontsize=12)
    ax2.text(2.1, 23.5, "three crossings\n= three equilibria", fontsize=11, color="0.35")
    ax2.annotate("", xy=(1.0, 29.3), xytext=(1.9, 25.2), arrowprops=dict(arrowstyle="-|>", color="0.35", lw=1.4))
    ax2.annotate("", xy=(3.55, 29.3), xytext=(3.2, 25.2), arrowprops=dict(arrowstyle="-|>", color="0.35", lw=1.4))
    ax2.set_xlim(0, 9); ax2.set_ylim(0, 50)
    ax2.set_xlabel("$c_A$ along the locus", fontsize=14)
    ax2.set_ylabel("$c_B + c_C$ at that equilibrium", fontsize=14)
    # inset-style zoom into the fold region
    axz = ax2.inset_axes([0.52, 0.52, 0.45, 0.4])
    m = (a > 0.6) & (a < 5.2)
    axz.plot(a[m], Tofa[m], color=PALETTE["hot"], lw=2.5, **CLEAN)
    axz.axhline(T, color=PALETTE["cold"], lw=1.5, ls="--", **CLEAN)
    for x, st in zip(eq_a, STAB):
        kw = marker(axz, st); kw["ms"] = 8; axz.plot([x], [T], "o", **kw)
    axz.set_xlim(0.6, 5.2); axz.set_ylim(27, 33)
    axz.set_title("zoom", fontsize=10)
    fig.tight_layout()
    fig.savefig(os.path.join(OUT, "edelstein-locus.png"), dpi=170, bbox_inches="tight", facecolor="white")
print("T(a) min/max in fold:", np.round(Tofa[(a > 0.8) & (a < 5)].min(), 3), np.round(Tofa[(a > 0.8) & (a < 5)].max(), 3))
