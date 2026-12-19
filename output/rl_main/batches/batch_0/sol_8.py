import math

def is_octagonal(n):
    x = 1 + math.sqrt(1 + 8 * n)
    return x.is_integer()
