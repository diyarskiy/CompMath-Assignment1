from problems import PROBLEMS, MULLER_F
from secant_muller import secant, muller

for name, f, g, df, a, b, x0 in PROBLEMS:
    r, s, st = secant(f, a, b)
    print(name, "Secant  ", r, len(s), s[-1] if s else "-", abs(f(r)), st)
    fc = MULLER_F[name]
    r, s, st = muller(fc, a, (a + b) / 2, b)
    print(name, "Muller  ", r, len(s), s[-1] if s else "-", abs(fc(r)), st)

fc = MULLER_F["P1"]
r, s, st = muller(fc, 4, 5, 6)
print("P1 extra Muller (4,5,6)", r, len(s), s[-1] if s else "-", abs(fc(r)), st)
