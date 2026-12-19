import math

def is_octagonal(n):
    # Calculate the octagonal number formula
    formula = 3 * n**2 - 2
    # Check if the number is a perfect square
    sqrt_value = math.isqrt(formula)
    return sqrt_value * sqrt_value == formula
