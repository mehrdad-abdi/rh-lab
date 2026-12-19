import math

def is_octagonal(n):
    a = (8 * n - 1) ** 0.5
    return a.is_integer()
