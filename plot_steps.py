import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

from problems import PROBLEMS, MULLER_F
from bisection_falsePosition import bisection, false_position
from fixedPoint_Newton import fixed_point, newton
from secant_muller import secant, muller


def run_all(name, f, g, df, a, b, x0):
    return {
        "Bisection": bisection(f, a, b),
        "False position": false_position(f, a, b),
        "Fixed-point": fixed_point(f, g, x0),
        "Secant": secant(f, a, b),
        "Newton": newton(f, df, x0),
        "Muller": muller(MULLER_F[name], a, (a + b) / 2, b),
    }


markers = {"Bisection": "o", "False position": "s", "Fixed-point": "^",
           "Secant": "D", "Newton": "v", "Muller": "x"}

for name, f, g, df, a, b, x0 in PROBLEMS:
    fig, ax = plt.subplots(figsize=(7, 4.5))
    for method, (root, steps, status) in run_all(name, f, g, df, a, b, x0).items():
        # iteration numbers start at 1; skip None (first bracketing trial) and zero steps
        pts = [(i, s) for i, s in enumerate(steps, start=1) if s is not None and s > 0]
        if pts:
            xs, ys = zip(*pts)
            ax.plot(xs, ys, marker=markers[method], markersize=4,
                    linewidth=1, label=f"{method} ({status})")
    ax.set_yscale("log")
    ax.set_xlabel("Iteration n")
    ax.set_ylabel(r"Step size $|x_n - x_{n-1}|$")
    ax.set_title(f"{name}: step size vs iteration")
    ax.grid(True, which="both", alpha=0.3)
    ax.legend(fontsize=7)
    fig.tight_layout()
    fig.savefig(f"plot_{name}.png", dpi=200)
    plt.close(fig)
    print("saved", f"plot_{name}.png")
