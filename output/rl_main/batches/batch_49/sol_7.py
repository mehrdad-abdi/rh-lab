import math

def perfect_squares(start, end):
    results = []
    for num in range(start, end + 1):
        root = math.isqrt(num)
        if root * root == num:
            results.append(num)
    return results
