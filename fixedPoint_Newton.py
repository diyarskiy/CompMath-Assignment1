import math

TOLERANCE = 1e-9
MAX_ITER = 200
DIVERGENCE_LIMIT = 1e12

def fixed_point(f, g, x0):
    x = x0
    steps = []

    if f(x) == 0:
        return x, steps, "converged"

    for i in range(MAX_ITER):
        try:
            next_x = g(x)
        except ZeroDivisionError:
            return x, steps, "failed"
        except OverflowError:
            return x, steps, "diverged"

        step = abs(next_x - x)
        steps.append(step)

        if not math.isfinite(next_x) or abs(next_x) > DIVERGENCE_LIMIT:
            return next_x, steps, "diverged"

        if step < TOLERANCE or f(next_x) == 0:
            return next_x, steps, "converged"

        x = next_x

    return x, steps, "max_iter"

def newton(f, df, x0):
    x = x0
    steps = []

    if f(x) == 0:
        return x, steps, "converged"

    for i in range(MAX_ITER):
        derivative = df(x)

        if derivative == 0:
            return x, steps, "failed"

        try:
            next_x = x - f(x) / derivative
        except ZeroDivisionError:
            return x, steps, "failed"
        except OverflowError:
            return x, steps, "diverged"

        step = abs(next_x - x)
        steps.append(step)

        if not math.isfinite(next_x) or abs(next_x) > DIVERGENCE_LIMIT:
            return next_x, steps, "diverged"

        if step < TOLERANCE or f(next_x) == 0:
            return next_x, steps, "converged"

        x = next_x

    return x, steps, "max_iter"