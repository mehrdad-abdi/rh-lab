import math

def perfect_squares(a, b):
    result = []
    for num in range(a, b + 1):
        sqrt = math.isqrt(num)
        if sqrt * sqrt == num:
            result.append(num)
    return result
