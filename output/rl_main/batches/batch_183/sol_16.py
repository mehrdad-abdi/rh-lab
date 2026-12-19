import math

def perfect_squares(a, b):
    result = []
    for num in range(a, b + 1):
        sqrt_num = math.isqrt(num)
        if sqrt_num * sqrt_num == num:
            result.append(num)
    return result
