import csv
import math

from problems import PROBLEMS, MULLER_F
from bisection_falsePosition import bisection, false_position
from fixedPoint_Newton import fixed_point, newton
from secant_muller import secant, muller


def residual(func, x):
    try:
        return abs(func(x))
    except (OverflowError, ZeroDivisionError, ValueError):
        return math.inf


def run_methods(name, f, g, df, a, b, x0):
    fc = MULLER_F[name]
    return [
        ("Bisection", f, bisection(f, a, b)),
        ("False position", f, false_position(f, a, b)),
        ("Fixed-point", f, fixed_point(f, g, x0)),
        ("Secant", f, secant(f, a, b)),
        ("Newton", f, newton(f, df, x0)),
        ("Muller", fc, muller(fc, a, (a + b) / 2, b)),
    ]


def make_row(problem, method, func, result):
    root, steps, status = result
    final_step = steps[-1] if steps and steps[-1] is not None else "-"
    return [problem, method, repr(root), len(steps), final_step,
            residual(func, root), status]


def main():
    rows = []
    for name, f, g, df, a, b, x0 in PROBLEMS:
        for method, func, result in run_methods(name, f, g, df, a, b, x0):
            rows.append(make_row(name, method, func, result))

    # Extra Muller run for P1 (Set C): starting points (4, 5, 6)
    fc = MULLER_F["P1"]
    rows.append(make_row("P1", "Muller (extra 4,5,6)", fc, muller(fc, 4, 5, 6)))

    with open("results.csv", "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(["problem", "method", "final_approximation",
                         "iterations", "final_step", "residual", "status"])
        writer.writerows(rows)

    for row in rows:
        print(*row)
    print(f"\nWrote {len(rows)} runs to results.csv")


if __name__ == "__main__":
    main()
