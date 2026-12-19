import math

def perfect_squares(min_val, max_val):
    result = []
    for num in range(min_val, max_val + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
