"""Generate the concept charts in assets/charts/.

Every chart is computed: simulations use fixed seeds, and the scaling-law
chart uses the parametric fit published in Hoffmann et al. (2022).
Run:  python tools/charts.py
"""
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

OUT = Path(__file__).resolve().parent.parent / "assets" / "charts"
OUT.mkdir(parents=True, exist_ok=True)

BLUE, ORANGE, AQUA = "#257de0", "#f47230", "#00b894"
INK, INK2, GRID = "#191919", "#666666", "#e6e6e6"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 10,
    "text.color": INK,
    "axes.labelcolor": INK2,
    "axes.edgecolor": "#bdbdbd",
    "axes.linewidth": 0.8,
    "axes.grid": True,
    "grid.color": GRID,
    "grid.linewidth": 0.8,
    "xtick.color": INK2,
    "ytick.color": INK2,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.titlesize": 11,
    "axes.titleweight": "bold",
    "axes.titlecolor": INK,
    "legend.frameon": False,
    "figure.facecolor": "white",
    "axes.facecolor": "white",
    "svg.hashsalt": "ai-ds-resources",
})


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", bbox_inches="tight", metadata={"Date": None})
    plt.close(fig)


def label_end(ax, x, y, text, color, dx=4, dy=0):
    ax.annotate(text, (x, y), xytext=(dx, dy), textcoords="offset points",
                color=INK, fontsize=9, va="center",
                bbox=dict(boxstyle="round,pad=0.2", fc="white", ec=color, lw=1))


# 1. Gradient descent vs momentum on an ill-conditioned bowl ---------------
def gradient_descent():
    f = lambda x, y: x**2 + 10 * y**2
    grad = lambda p: np.array([2 * p[0], 20 * p[1]])

    def run(lr, beta, steps=30):
        p, v, path = np.array([-9.0, 2.0]), np.zeros(2), []
        for _ in range(steps):
            path.append(p.copy())
            v = beta * v + grad(p)
            p = p - lr * v
        path.append(p.copy())
        return np.array(path)

    gd, mom = run(0.09, 0.0), run(0.03, 0.7)
    xs, ys = np.meshgrid(np.linspace(-10, 10, 300), np.linspace(-3, 3, 300))
    fig, ax = plt.subplots(figsize=(8, 3.6))
    ax.contour(xs, ys, f(xs, ys), levels=np.geomspace(0.5, 120, 12),
               colors="#c8c8c8", linewidths=0.8)
    for path, c, name in [(gd, BLUE, "Gradient descent (lr 0.09)"),
                          (mom, ORANGE, "Momentum (lr 0.03, beta 0.7)")]:
        ax.plot(path[:, 0], path[:, 1], color=c, lw=2, marker="o", ms=4,
                mec="white", mew=1, label=name)
    ax.plot(0, 0, marker="*", ms=12, color=INK)
    ax.set(title="Optimization: 30 steps on f(x, y) = x² + 10y²",
           xlabel="x", ylabel="y", xlim=(-10, 10), ylim=(-3, 3))
    ax.grid(False)
    ax.legend(loc="upper right", fontsize=9)
    save(fig, "gradient-descent")


# 2. Central limit theorem --------------------------------------------------
def clt():
    rng = np.random.default_rng(0)
    fig, axes = plt.subplots(1, 4, figsize=(10, 2.8), sharey=False)
    for ax, n in zip(axes, [1, 2, 10, 30]):
        means = rng.exponential(1.0, size=(20000, n)).mean(axis=1)
        ax.hist(means, bins=40, range=(0, 4), density=True, color=BLUE,
                edgecolor="white", linewidth=1)
        x = np.linspace(0, 4, 300)
        sd = 1 / np.sqrt(n)
        ax.plot(x, np.exp(-0.5 * ((x - 1) / sd) ** 2) / (sd * np.sqrt(2 * np.pi)),
                color=INK2, lw=2, ls="--")
        ax.set_title(f"n = {n}")
        ax.set_xlabel("sample mean")
        ax.set_yticks([])
    axes[0].set_ylabel("density")
    fig.suptitle("Central limit theorem: means of n draws from Exponential(1) "
                 "(dashed: normal approximation)", fontsize=11, x=0.02, ha="left",
                 fontweight="bold")
    fig.tight_layout()
    save(fig, "central-limit-theorem")


# 3. Bias-variance trade-off --------------------------------------------------
def bias_variance():
    rng = np.random.default_rng(1)
    truth = lambda x: np.sin(2 * np.pi * x)
    degrees = np.arange(0, 10)
    x_val = rng.uniform(0, 1, 500)
    y_val = truth(x_val) + rng.normal(0, 0.3, 500)
    tr, va = np.zeros(len(degrees)), np.zeros(len(degrees))
    reps = 200
    for _ in range(reps):
        x = rng.uniform(0, 1, 20)
        y = truth(x) + rng.normal(0, 0.3, 20)
        for i, d in enumerate(degrees):
            c = np.polynomial.polynomial.polyfit(x - 0.5, y, d)
            tr[i] += np.mean((np.polynomial.polynomial.polyval(x - 0.5, c) - y) ** 2)
            va[i] += np.mean((np.polynomial.polynomial.polyval(x_val - 0.5, c) - y_val) ** 2)
    tr, va = tr / reps, va / reps

    fig, (a1, a2) = plt.subplots(1, 2, figsize=(10, 3.6))
    x = rng.uniform(0, 1, 20)
    y = truth(x) + rng.normal(0, 0.3, 20)
    grid = np.linspace(0, 1, 300)
    a1.scatter(x, y, s=28, color=INK2, zorder=3, edgecolor="white", lw=1)
    a1.plot(grid, truth(grid), color="#bdbdbd", lw=2, ls="--")
    for d, c, name in [(1, BLUE, "degree 1 (underfit)"), (3, AQUA, "degree 3"),
                       (9, ORANGE, "degree 9 (overfit)")]:
        coef = np.polynomial.polynomial.polyfit(x - 0.5, y, d)
        a1.plot(grid, np.polynomial.polynomial.polyval(grid - 0.5, coef), color=c, lw=2, label=name)
    a1.set(ylim=(-2, 2), title="Fits to 20 noisy points (dashed: true function)",
           xlabel="x", ylabel="y")
    a1.legend(fontsize=8, loc="lower left")

    a2.plot(degrees, tr, color=BLUE, lw=2, marker="o", ms=5, mec="white")
    a2.plot(degrees, va, color=ORANGE, lw=2, marker="o", ms=5, mec="white")
    a2.set_yscale("log")
    label_end(a2, degrees[-1], tr[-1], "training error", BLUE, dy=-2)
    label_end(a2, degrees[-1], va[-1], "validation error", ORANGE)
    best = degrees[np.argmin(va)]
    a2.axvline(best, color="#bdbdbd", lw=1, ls=":")
    a2.annotate(f"best: degree {best}", (best, va.min()), xytext=(8, 10),
                textcoords="offset points", fontsize=9, color=INK)
    a2.set(title=f"Average error over {reps} training sets", xlabel="polynomial degree (model complexity)",
           ylabel="mean squared error (log)", xlim=(-0.5, 12.5))
    fig.tight_layout()
    save(fig, "bias-variance")


# 4. Activation functions and their gradients --------------------------------
def activations():
    x = np.linspace(-5, 5, 400)
    sig = 1 / (1 + np.exp(-x))
    gelu = 0.5 * x * (1 + np.tanh(np.sqrt(2 / np.pi) * (x + 0.044715 * x**3)))
    funcs = {
        "Sigmoid": (sig, sig * (1 - sig)),
        "Tanh": (np.tanh(x), 1 - np.tanh(x) ** 2),
        "ReLU": (np.maximum(0, x), (x > 0).astype(float)),
        "GELU": (gelu, np.gradient(gelu, x)),
    }
    fig, axes = plt.subplots(1, 4, figsize=(10, 2.8), sharey=True)
    for ax, (name, (fx, dfx)) in zip(axes, funcs.items()):
        ax.plot(x, fx, color=BLUE, lw=2, label="f(x)")
        ax.plot(x, dfx, color=ORANGE, lw=2, label="f'(x)")
        ax.set_title(name)
        ax.set_ylim(-1.2, 2.2)
        ax.axhline(0, color="#bdbdbd", lw=0.8)
    axes[0].legend(fontsize=8, loc="upper left")
    fig.suptitle("Activation functions (blue) and their derivatives (orange): "
                 "small derivatives slow learning in deep networks",
                 fontsize=11, x=0.02, ha="left", fontweight="bold")
    fig.tight_layout()
    save(fig, "activation-functions")


# 5. Compute-optimal scaling (Chinchilla parametric fit) ---------------------
def scaling():
    E, A, B, a, b = 1.69, 406.4, 410.7, 0.34, 0.28  # Hoffmann et al. 2022, approach 3
    N = np.logspace(7.5, 12.5, 400)
    fig, ax = plt.subplots(figsize=(8, 3.8))
    for C, c, cl in [(1e19, BLUE, "10¹⁹"), (1e21, ORANGE, "10²¹"), (1e23, AQUA, "10²³")]:
        D = C / (6 * N)
        L = E + A / N**a + B / D**b
        mask = L < 4.2
        ax.plot(N[mask], L[mask], color=c, lw=2)
        i = np.argmin(L)
        ax.plot(N[i], L[i], "o", color=c, ms=7, mec="white", mew=1.5)
        ax.annotate(f"{cl} FLOPs\nbest ≈ {N[i]/1e9:.1f}B params",
                    (N[i], L[i]), xytext=(0, -30), textcoords="offset points",
                    ha="center", fontsize=8.5, color=INK,
                    bbox=dict(boxstyle="round,pad=0.25", fc="white", ec=c, lw=1))
    ax.set_xscale("log")
    ax.set(title="Scaling laws: for a fixed compute budget there is an optimal model size",
           xlabel="model parameters N (log scale)", ylabel="predicted loss", ylim=(1.65, 4.2))
    fig.text(0.125, -0.06, "Curves: L(N, D) = 1.69 + 406.4/N^0.34 + 410.7/D^0.28 with D = C / 6N, "
             "the parametric fit from Hoffmann et al. (2022). Dots mark the compute-optimal size.",
             fontsize=8, color=INK2)
    save(fig, "scaling-laws")


# 6. Diffusion forward process ------------------------------------------------
def diffusion():
    rng = np.random.default_rng(2)
    n = 600
    t = rng.uniform(0, np.pi, n)
    half = n // 2
    x0 = np.c_[np.r_[np.cos(t[:half]), 1 - np.cos(t[half:])],
               np.r_[np.sin(t[:half]), 0.5 - np.sin(t[half:])]]
    x0 += rng.normal(0, 0.05, x0.shape)
    x0 = (x0 - x0.mean(0)) / x0.std(0)
    betas = np.linspace(1e-4, 0.02, 1000)
    abar = np.cumprod(1 - betas)
    eps = rng.normal(size=x0.shape)
    fig, axes = plt.subplots(1, 5, figsize=(10.5, 2.4))
    for ax, step in zip(axes, [0, 50, 150, 400, 999]):
        xt = np.sqrt(abar[step]) * x0 + np.sqrt(1 - abar[step]) * eps
        ax.scatter(xt[:, 0], xt[:, 1], s=4, color=BLUE, alpha=0.7, lw=0)
        ax.set_title(f"t = {step}" if step else "t = 0 (data)")
        ax.set(xlim=(-3.5, 3.5), ylim=(-3.5, 3.5), xticks=[], yticks=[], aspect="equal")
    fig.suptitle("Diffusion forward process: data is gradually turned into Gaussian noise; "
                 "the model learns to reverse it", fontsize=11, x=0.02, ha="left",
                 fontweight="bold")
    fig.tight_layout()
    save(fig, "diffusion-forward")


# 7. Exploration vs exploitation (10-armed bandit) ---------------------------
def bandit():
    rng = np.random.default_rng(3)
    runs, steps, k = 2000, 1000, 10
    fig, ax = plt.subplots(figsize=(8, 3.6))
    offsets = {0.0: 0, 0.01: -7, 0.1: 7}
    for eps, c in [(0.0, BLUE), (0.01, ORANGE), (0.1, AQUA)]:
        q = rng.normal(0, 1, (runs, k))
        est, cnt = np.zeros((runs, k)), np.zeros((runs, k))
        rewards = np.zeros(steps)
        idx = np.arange(runs)
        for s in range(steps):
            greedy = est.argmax(1)
            explore = rng.random(runs) < eps
            a = np.where(explore, rng.integers(0, k, runs), greedy)
            r = q[idx, a] + rng.normal(0, 1, runs)
            cnt[idx, a] += 1
            est[idx, a] += (r - est[idx, a]) / cnt[idx, a]
            rewards[s] = r.mean()
        ax.plot(np.arange(1, steps + 1), rewards, color=c, lw=1.6)
        label_end(ax, steps, rewards[-50:].mean(), f"ε = {eps}", c, dy=offsets[eps])
    ax.set(title="Exploration vs exploitation: ε-greedy agents on a 10-armed bandit (2,000 runs)",
           xlabel="step", ylabel="average reward", xlim=(0, 1130))
    save(fig, "bandit-exploration")


if __name__ == "__main__":
    for fn in [gradient_descent, clt, bias_variance, activations, scaling, diffusion, bandit]:
        fn()
        print("ok", fn.__name__)
