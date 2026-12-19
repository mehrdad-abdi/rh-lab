import math

def next_Perfect_Square(n):
    root = math.ceil(math.sqrt(n))
    return root * root

# Test cases
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
