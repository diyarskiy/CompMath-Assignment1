from problems import PROBLEMS
from fixedPoint_Newton import fixed_point, newton

for name, f, g, df, a, b, x0 in PROBLEMS:
    root, steps, status = fixed_point(f, g, x0)

    print(name, "Fixed-point")
    print("Root:", root)
    print("Iterations:", len(steps))
    print("Final step:", steps[-1] if steps else "-")
    print("Residual:", abs(f(root)))
    print("Status:", status)
    print()

    root, steps, status = newton(f, df, x0)

    print(name, "Newton")
    print("Root:", root)
    print("Iterations:", len(steps))
    print("Final step:", steps[-1] if steps else "-")
    print("Residual:", abs(f(root)))
    print("Status:", status)
    print()