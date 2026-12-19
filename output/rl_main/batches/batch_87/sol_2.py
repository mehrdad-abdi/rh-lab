import math

def perfect_squares(x, y):
    result = []
    for num in range(x, y + 1):
        if math.isqrt(num) ** 2 == num:
            result.append(num)
    return result
