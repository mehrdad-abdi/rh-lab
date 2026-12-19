import math

def next_Perfect_Square(n):
    # Square root of n, rounded up
    root = math.ceil(math.sqrt(n))
    # Squaring the root to find the next perfect square
    next_square = root * root
    return next_square
