import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        if math.isqrt(num) ** 2 == num:
            result.append(num)
    return result
