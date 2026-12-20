import math


# P1
def f1(x):
    return x**3 - 5*x**2 + 11*x - 15

def g1(x):
    return x - f1(x) / 8

def df1(x):
    return 3*x**2 - 10*x + 11


# P2
def f2(x):
    return math.exp(-x) - 3*x

def g2(x):
    return math.exp(-x) / 3

def df2(x):
    return -math.exp(-x) - 3


# P3
def f3(x):
    return (x-3)**3

def g3(x):
    return x - f3(x)

def df3(x):
    return 3*(x-3)**2


# P4
def f4(x):
    return math.atan(x-3)

def g4(x):
    return x - math.atan(x-3)

def df4(x):
    return 1 / (1 + (x-3)**2)


# Starting values
PROBLEMS = [
    ("P1", f1, g1, df1, 1.5, 5, 4.2),
    ("P2", f2, g2, df2, 0, 1, 0.5),
    ("P3", f3, g3, df3, 2, 4.5, 4.5),
    ("P4", f4, g4, df4, -1, 9, 5),
]

import cmath

def f2_c(x):
    return cmath.exp(-x) - 3*x

def f4_c(x):
    return cmath.atan(x - 3)

MULLER_F = {"P1": f1, "P2": f2_c, "P3": f3, "P4": f4_c}