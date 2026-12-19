import math

def next_Perfect_Square(number):
    # Calculate the square root of the number
    root = math.sqrt(number)
    # Round up to the nearest whole number
    rounded_root = math.ceil(root)
    # Square the rounded root to get the next perfect square
    next_square = rounded_root ** 2
    return next_square
