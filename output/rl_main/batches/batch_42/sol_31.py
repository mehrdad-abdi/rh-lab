import math

def is_octagonal(n):
    formula = (3 * math.sqrt(10 * n) + 1) / 2
    return int(formula) == formula
