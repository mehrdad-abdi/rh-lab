import math

def is_perfect_square(n):
    if n < 0:
        return False
    s = int(math.sqrt(n))
    return s * s == n
