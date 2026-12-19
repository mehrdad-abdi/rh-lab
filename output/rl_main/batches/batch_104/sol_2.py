import math

def is_octagonal(n):
    # The formula to find the nth octagonal number is 3n^2 - 2n
    x = 1 + 2 * math.sqrt(24 * n + 1)
    return x.is_integer() and (3 * n**2 - 2 * n).is_integer()
