import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        sqrt = math.isqrt(num)
        if sqrt * sqrt == num:
            result.append(num)
    return result
