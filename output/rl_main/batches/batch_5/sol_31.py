import math

def next_Perfect_Square(number):
    # Calculate the square root of the given number
    root = math.sqrt(number)
    # Round up the root to the nearest whole number
    next_root = math.ceil(root)
    # Return the square of the next root
    return next_root ** 2
