import math

def is_octagonal(n):
    # The formula to find the nth octagonal number is 3n^2 - 2n
    x = 1 + math.sqrt(1 + 12 * n)
    y = 3 * n - 2
    return int(x) == y
