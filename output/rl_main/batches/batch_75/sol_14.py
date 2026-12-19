import math

def perfect_squares(lower, upper):
    result = []
    for num in range(lower, upper + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
