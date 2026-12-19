import math

def is_octagonal(n):
    # Formula to find the nth octagonal number: O(n) = 3n^2 - 1
    term = 3 * n**2 - 1
    # Check if the term is a perfect square
    sqrt_term = int(math.isqrt(term))
    return sqrt_term * sqrt_term == term
