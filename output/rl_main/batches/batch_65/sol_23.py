import math

def is_octagonal(n):
    # Formula to check if a number is octagonal
    # n = (sqrt(8*n + 1) + 1) / 4
    # If n is an integer, n is an octagonal number
    result = math.isqrt(8 * n + 1)
    return result * (result + 1) // 2 == n
