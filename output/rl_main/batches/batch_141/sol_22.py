import math

def is_perfect_square(n):
    sqrt_n = int(math.isqrt(n))
    return sqrt_n * sqrt_n == n
