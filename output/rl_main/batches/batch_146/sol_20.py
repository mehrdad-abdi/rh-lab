import math

def perfect_squares(x, y):
    result = []
    for num in range(x, y + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
