import cmath
import math

TOLERANCE = 1e-9
MAX_ITER = 200
DIVERGENCE_LIMIT = 1e12


def secant(f, a, b):
    x_prev, x = a, b
    steps = []

    try:
        if f(x_prev) == 0:
            return x_prev, steps, "converged"
        if f(x) == 0:
            return x, steps, "converged"
    except (ZeroDivisionError, ValueError):
        return x, steps, "failed"
    except OverflowError:
        return x, steps, "diverged"

    for _ in range(MAX_ITER):
        try:
            f_prev, f_x = f(x_prev), f(x)
            denominator = f_x - f_prev
            if denominator == 0:
                return x, steps, "failed"
            next_x = x - f_x * (x - x_prev) / denominator
        except (ZeroDivisionError, ValueError):
            return x, steps, "failed"
        except OverflowError:
            return x, steps, "diverged"

        step = abs(next_x - x)
        steps.append(step)

        if not math.isfinite(next_x) or abs(next_x) > DIVERGENCE_LIMIT:
            return next_x, steps, "diverged"

        try:
            f_next = f(next_x)
        except (ZeroDivisionError, ValueError):
            return next_x, steps, "failed"
        except OverflowError:
            return next_x, steps, "diverged"

        if f_next == 0 or step < TOLERANCE:
            return next_x, steps, "converged"

        x_prev, x = x, next_x

    return x, steps, "max_iter"


def muller(f, x0, x1, x2):
    """f must accept complex numbers (use cmath inside f)."""
    x0, x1, x2 = complex(x0), complex(x1), complex(x2)
    steps = []

    try:
        for p in (x0, x1, x2):
            if f(p) == 0:
                return p, steps, "converged"
    except (ZeroDivisionError, ValueError):
        return x2, steps, "failed"
    except OverflowError:
        return x2, steps, "diverged"

    for _ in range(MAX_ITER):
        try:
            f0, f1, f2 = f(x0), f(x1), f(x2)
            h1, h2 = x1 - x0, x2 - x1
            d1 = (f1 - f0) / h1
            d2 = (f2 - f1) / h2
            c2 = (d2 - d1) / (h2 + h1)
            b = c2 * h2 + d2
            disc = cmath.sqrt(b * b - 4 * c2 * f2)

            # choose the sign giving the larger denominator (smaller step)
            den = b + disc if abs(b + disc) >= abs(b - disc) else b - disc
            if den == 0:
                return x2, steps, "failed"
            x3 = x2 - 2 * f2 / den
        except (ZeroDivisionError, ValueError):
            return x2, steps, "failed"
        except OverflowError:
            return x2, steps, "diverged"

        step = abs(x3 - x2)
        steps.append(step)

        if not (cmath.isfinite(x3)) or abs(x3) > DIVERGENCE_LIMIT:
            return x3, steps, "diverged"

        try:
            f3 = f(x3)
        except (ZeroDivisionError, ValueError):
            return x3, steps, "failed"
        except OverflowError:
            return x3, steps, "diverged"

        if f3 == 0 or step < TOLERANCE:
            return x3, steps, "converged"

        x0, x1, x2 = x1, x2, x3

    return x2, steps, "max_iter"
