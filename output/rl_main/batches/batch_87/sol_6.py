import math

def perfect_squares(start, end):
    perfects = []
    for num in range(start, end + 1):
        root = math.isqrt(num)
        if root * root == num:
            perfects.append(num)
    return perfects
