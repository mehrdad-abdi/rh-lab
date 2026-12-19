import math

def is_octagonal(n):
    # The formula for the nth octagonal number is n * (3n - 2)
    formula_result = n * (3 * n - 2)
    # Check if the formula result is an integer by taking the square root and squaring it back
    sqrt_result = math.isqrt(formula_result)
    return sqrt_result * sqrt_result == formula_result
