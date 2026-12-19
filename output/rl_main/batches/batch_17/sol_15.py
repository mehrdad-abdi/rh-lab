import math

def perfect_squares(x, y):
    return [i for i in range(x, y + 1) if math.isqrt(i) ** 2 == i]
