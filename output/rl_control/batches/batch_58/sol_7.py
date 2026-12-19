import math

def next_Perfect_Square(n):
    # Calculate the square root of n
    root = math.sqrt(n)
    # Find the next whole number greater than or equal to the square root
    next_sqrt = math.ceil(root)
    # Return the square of this next whole number
    return next_sqrt ** 2
