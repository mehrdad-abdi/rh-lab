import math

def next_Perfect_Square(n):
    # Find the square root of n and round it up to the nearest integer
    root = math.ceil(math.sqrt(n))
    # Return the square of the rounded-up root
    return root * root

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
