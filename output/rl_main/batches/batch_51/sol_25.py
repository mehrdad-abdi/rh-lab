import math

def perfect_squares(start, end):
    result = []
    for i in range(start, end + 1):
        root = math.isqrt(i)
        if root * root == i:
            result.append(i)
    return result
