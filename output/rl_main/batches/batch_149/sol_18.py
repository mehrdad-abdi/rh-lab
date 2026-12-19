import math

def next_Perfect_Square(n):
    root = math.isqrt(n)
    root_next = root + 1
    return root_next * root_next
