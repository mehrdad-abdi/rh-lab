import math

def next_Perfect_Square(x):
    root = math.sqrt(x)
    if root.is_integer():
        return (root + 1) ** 2
    else:
        return (root + 1) ** 2

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
