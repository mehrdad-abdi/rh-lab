import math

def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        sqrt_num = math.isqrt(num)
        if sqrt_num * sqrt_num == num:
            result.append(num)
    return result
