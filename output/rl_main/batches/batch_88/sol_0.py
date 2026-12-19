import math

def is_octagonal(n):
    # The formula for the nth octagonal number is 4n^2 - 3n
    equation = 4 * n**2 - 3 * n
    # Check if the equation is a perfect square
    sqrt_val = math.isqrt(equation)
    return sqrt_val * sqrt_val == equation
