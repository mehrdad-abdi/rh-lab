import math

def is_octagonal(n):
    x = int((2 * n + 0.5) * math.sqrt(3))
    return x * (3 * x - 2) == 2 * n
