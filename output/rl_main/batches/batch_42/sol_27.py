import math

def is_octagonal(n):
    x = (math.sqrt(8 * n + 1) + 1) / 4
    return x.is_integer()
