import math

def is_octagonal(n):
    # The formula to check if a number is octagonal is:
    # 8*n^2 - 7 = k
    # where k is the nth octagonal number
    k = 8*n**2 - 7
    # Check if k is a perfect square
    s = int(math.isqrt(k))
    return s*s == k
