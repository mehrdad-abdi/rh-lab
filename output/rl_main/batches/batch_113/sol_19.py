import math

def is_perfect_square(n):
    s = int(math.sqrt(n))
    return s * s == n
