import math

TOLERANCE = 1e-9
MAX_ITER = 200
DIVERGENCE_LIMIT = 1e12


def bisection(f, a, b):
    def trial(a, b, fa, fb):
        # Bisect the current interval.
        return (a + b) / 2

    return _bracketing_method(f, a, b, trial)


def false_position(f, a, b):
    def trial(a, b, fa, fb):
        # Intersect the secant through the endpoints with the x-axis.
        denominator = fb - fa
        if denominator == 0:
            raise ZeroDivisionError
        if not math.isfinite(denominator):
            return math.nan
        return (a * fb - b * fa) / denominator

    return _bracketing_method(f, a, b, trial)


def _bracketing_method(f, a, b, trial):
    steps = []
    x = a
    previous_x = None

    if not math.isfinite(a) or not math.isfinite(b):
        return a if not math.isfinite(a) else b, steps, "diverged"

    try:
        fa = f(a)
        if fa == 0:
            return a, steps, "converged"

        fb = f(b)
        if fb == 0:
            return b, steps, "converged"
    except (ZeroDivisionError, ValueError):
        return x, steps, "failed"
    except OverflowError:
        return x, steps, "diverged"

    if not math.isfinite(fa) or not math.isfinite(fb):
        return x, steps, "diverged"

    # Compare signs directly to avoid overflow or underflow in fa * fb.
    if (fa > 0) == (fb > 0):
        return x, steps, "no_bracket"

    for i in range(MAX_ITER):
        try:
            x = trial(a, b, fa, fb)
        except (ZeroDivisionError, ValueError):
            return x, steps, "failed"
        except OverflowError:
            return x, steps, "diverged"

        # Count the first trial even though it has no previous trial point.
        step = None if previous_x is None else abs(x - previous_x)
        steps.append(step)

        if not math.isfinite(x) or abs(x) > DIVERGENCE_LIMIT:
            return x, steps, "diverged"

        try:
            fx = f(x)
        except (ZeroDivisionError, ValueError):
            return x, steps, "failed"
        except OverflowError:
            return x, steps, "diverged"

        if not math.isfinite(fx):
            return x, steps, "diverged"

        if fx == 0 or (step is not None and step < TOLERANCE):
            return x, steps, "converged"

        # Keep the half of the interval with opposite endpoint signs.
        if (fa > 0) == (fx > 0):
            a, fa = x, fx
        else:
            b, fb = x, fx

        previous_x = x

    return x, steps, "max_iter"
