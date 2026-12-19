import math

def next_Perfect_Square(num):
    root = int(math.isqrt(num))
    next_root = root + 1
    return next_root ** 2
