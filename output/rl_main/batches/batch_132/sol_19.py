import math

def next_Perfect_Square(num):
    root = math.isqrt(num)
    root += 1
    return root * root
