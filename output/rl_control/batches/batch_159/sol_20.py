import math

def next_Perfect_Square(n):
    # Calculate the square root of n and round it up to the nearest integer
    root = math.ceil(math.sqrt(n))
    # Square the rounded-up root to get the next perfect square
    next_square = root ** 2
    return next_square

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
