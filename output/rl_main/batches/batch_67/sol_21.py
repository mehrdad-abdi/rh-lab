import math

def is_perfect_square(n):
    root = math.isqrt(n)
    return n == root * root
