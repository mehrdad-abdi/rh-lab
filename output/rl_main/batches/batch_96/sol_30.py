import math

def next_Perfect_Square(num):
    root = math.isqrt(num)
    root_next = root + 1
    return root_next * root_next
