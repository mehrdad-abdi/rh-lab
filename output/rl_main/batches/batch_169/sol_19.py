import math

def next_Perfect_Square(num):
    root = int(math.isqrt(num)) + 1
    return (root ** 2)
