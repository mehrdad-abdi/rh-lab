import math

def next_Perfect_Square(n):
    root = math.isqrt(n)
    root += 1
    return (root * root)
