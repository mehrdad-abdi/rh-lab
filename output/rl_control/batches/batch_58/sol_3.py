import math

def next_Perfect_Square(n):
    root = math.sqrt(n)
    return math.ceil(root) ** 2

# Test cases to verify the correctness of the function
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
