import math

def is_perfect_square(n):
    root = int(math.isqrt(n))
    return root * root == n
