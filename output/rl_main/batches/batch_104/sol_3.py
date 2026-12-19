import math

def is_octagonal(n):
    # The formula to find the nth octagonal number is n * (3n - 2)
    x = 3 * n - 2
    # Check if the number is a perfect square
    s = int(math.isqrt(x))
    return s * s == x
