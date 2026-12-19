import math

def next_Perfect_Square(n):
    root = int(math.isqrt(n))
    return (root + 1)**2
