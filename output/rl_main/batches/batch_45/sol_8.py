import math

def next_Perfect_Square(number):
    root = math.isqrt(number)
    next_root = root + 1
    return (next_root ** 2)
