import math

def is_octagonal(n):
    # The formula for the nth octagonal number is 3n^2 - 2n
    value = 3 * n * n - 2 * n
    # Check if the value is a perfect square
    root = int(math.isqrt(value))
    return root * root == value
