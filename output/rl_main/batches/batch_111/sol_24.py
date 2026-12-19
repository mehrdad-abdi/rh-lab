import math

def is_octagonal(n):
    equation = (8 * n * n - 2 * n) ** 0.5
    return equation.is_integer()
