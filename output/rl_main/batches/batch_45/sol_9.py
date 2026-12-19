import math

def next_Perfect_Square(n):
    # Square root of n, rounded up
    root = math.ceil(math.sqrt(n))
    # Square of the rounded-up root
    next_square = root ** 2
    return next_square
