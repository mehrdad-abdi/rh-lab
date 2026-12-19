import math

def is_octagonal(n):
    equation = (math.sqrt(8 * n + 1) + 1) / 4
    return equation.is_integer()
