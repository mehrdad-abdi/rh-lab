import math

def is_octagonal(n):
    equation = (8 * n**2 - 1) ** 0.5
    return equation.is_integer()
