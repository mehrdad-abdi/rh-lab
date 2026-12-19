import math

def is_octagonal(n):
    expression = (8 * n**2 - 1)**0.5
    return expression.is_integer()
