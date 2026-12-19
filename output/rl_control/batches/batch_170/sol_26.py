import math

def next_Perfect_Square(number):
    # Calculate the square root of the number
    root = math.sqrt(number)
    # Round up to the nearest whole number
    next_root = math.ceil(root)
    # Return the next perfect square
    return (next_root + 1) ** 2

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
