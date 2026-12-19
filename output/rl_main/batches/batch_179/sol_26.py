import math

def perfect_squares(a, b):
    result = []
    for num in range(a, b + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
