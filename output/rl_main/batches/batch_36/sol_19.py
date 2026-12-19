import math

def next_Perfect_Square(n):
    root = math.isqrt(n)
    if (root + 1) ** 2 > n:
        return (root + 1) ** 2
    else:
        return (root - 1) ** 2
