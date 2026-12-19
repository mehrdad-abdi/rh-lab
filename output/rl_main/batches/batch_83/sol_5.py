import math

def next_Perfect_Square(n):
    root = math.isqrt(n)
    next_root = root + 1
    return (next_root * next_root)
