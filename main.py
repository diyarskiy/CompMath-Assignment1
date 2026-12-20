from problems import PROBLEMS, MULLER_F
from bisection_falsePosition import bisection, false_position
from fixedPoint_Newton import fixed_point, newton
from secant_muller import secant, muller


def make_result(problem, method, f, result):
    root, steps, status = result

    return {
        "problem": problem,
        "method": method,
        "root": root,
        "iterations": len(steps),
        "final_step": steps[-1] if steps and steps[-1] is not None else "-",
        "residual": abs(f(root)),
        "status": status,
    }


def collect_results():
    results = []

    for name, f, g, df, a, b, x0 in PROBLEMS:
        fc = MULLER_F[name]

        methods = [
            ("Bisection", f, bisection(f, a, b)),
            ("False position", f, false_position(f, a, b)),
            ("Fixed-point", f, fixed_point(f, g, x0)),
            ("Secant", f, secant(f, a, b)),
            ("Newton", f, newton(f, df, x0)),
            ("Muller", fc, muller(fc, a, (a + b) / 2, b)),
        ]

        for method, func, result in methods:
            results.append(make_result(name, method, func, result))

    fc = MULLER_F["P1"]
    extra = muller(fc, 4, 5, 6)
    results.append(make_result("P1", "Muller extra", fc, extra))

    return results


if __name__ == "__main__":
    for result in collect_results():
        print(result)