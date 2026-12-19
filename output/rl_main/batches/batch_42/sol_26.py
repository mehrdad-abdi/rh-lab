import math

def is_octagonal(n):
    x = math.sqrt(1 + 8 * n)
    if x.is_integer():
        return int(x) * (3 * int(x) - 1) // 2
    else:
        return None
