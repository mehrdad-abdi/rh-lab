import math

def is_octagonal(n):
    equation = (8 * n + 1) ** 0.5
    return equation.is_integer() and (8 * n + 1) % 7 == 0
