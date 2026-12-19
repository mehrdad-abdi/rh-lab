import math

def is_octagonal(n):
    # Formula to calculate the nth octagonal number: 3n^2 - 2n
    x = math.sqrt(9 * n**2 - 8)
    return x.is_integer()
