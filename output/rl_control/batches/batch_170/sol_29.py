def next_Perfect_Square(n):
    import math
    root = math.isqrt(n) + 1
    return root * root

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
