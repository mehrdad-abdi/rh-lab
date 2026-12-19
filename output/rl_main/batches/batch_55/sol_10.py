import math

def is_octagonal(n):
    # Octagonal number formula: O_n = 3n^2 - 2n
    formula_result = 3 * n**2 - 2 * n
    # Check if the result is a perfect square
    sqrt_result = int(math.isqrt(formula_result))
    return sqrt_result * sqrt_result == formula_result
