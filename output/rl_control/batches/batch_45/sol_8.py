import math

def next_Perfect_Square(number):
    # Calculate the square root of the number
    sqrt = math.sqrt(number)
    # Round up to the next whole number
    next_sqrt = math.ceil(sqrt)
    # Square the next whole number
    return next_sqrt * next_sqrt
