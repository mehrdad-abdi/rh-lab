import math

def is_octagonal(n):
    formula = (math.sqrt(8 * n + 1) + 1) / 4
    return formula.is_integer()
