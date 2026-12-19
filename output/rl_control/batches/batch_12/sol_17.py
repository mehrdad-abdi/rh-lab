import math

def next_Perfect_Square(n):
    # Calculate the square root of n and round it up
    root = math.ceil(math.sqrt(n))
    # Return the square of the rounded up root
    return root ** 2
