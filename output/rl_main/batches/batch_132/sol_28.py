import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        root = math.isqrt(num)
        if root * root == num:
            result.append(num)
    return result
