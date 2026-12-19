import math

def next_Perfect_Square(n):
    # Calculate the square root of n
    root = math.sqrt(n)
    # Round up the root to the nearest whole number
    next_int = math.ceil(root)
    # Square the next integer to find the next perfect square
    next_square = next_int * next_int
    return next_square
