import math

def next_Perfect_Square(n):
    # Calculate the square root of n
    sqrt_n = math.sqrt(n)
    # Round up the square root to get the next integer
    next_sqrt = math.ceil(sqrt_n)
    # Return the square of the next integer
    return next_sqrt ** 2
