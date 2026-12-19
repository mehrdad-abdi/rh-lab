import math

def is_octagonal(n):
    # The formula for the nth octagonal number is 3n^2 - 2n
    formula = 3 * n**2 - 2 * n
    # Calculate the square root of the formula and check if it's an integer
    square_root = math.isqrt(formula)
    # If the square of the integer equals the formula, it's an octagonal number
    return square_root * square_root == formula
