import math

def next_Perfect_Square(n):
    # Calculate the square root of n and round it up to the nearest whole number
    root = math.ceil(math.sqrt(n))
    # Return the square of the rounded up root, which is the next perfect square
    return root ** 2
