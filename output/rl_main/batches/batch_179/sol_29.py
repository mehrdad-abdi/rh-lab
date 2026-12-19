import math

def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
