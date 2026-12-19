import math

def next_Perfect_Square(num):
    root = math.isqrt(num)
    next_root = root + 1
    return (next_root * next_root)
