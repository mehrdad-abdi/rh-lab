import math

def next_Perfect_Square(number):
    root = math.isqrt(number) + 1
    return (root - 1) ** 2 + 1
