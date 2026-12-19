import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        sqrt_val = math.isqrt(num)
        if sqrt_val * sqrt_val == num:
            result.append(num)
    return result
