import math

def is_octagonal(n):
    formula = (math.sqrt(8 * n + 1) + 1) / 4
    return math.isclose(formula, round(formula), rel_tol=1e-9)
