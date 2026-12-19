import math

def next_Perfect_Square(num):
    root = int(math.isqrt(num))
    return (root + 1) ** 2
