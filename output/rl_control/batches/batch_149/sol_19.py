import math

def next_Perfect_Square(n):
    root = math.isqrt(n)
    return (root + 1) ** 2

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
