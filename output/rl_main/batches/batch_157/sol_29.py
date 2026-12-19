import math

def perfect_squares(low, high):
    result = []
    for num in range(low, high + 1):
        root = int(math.sqrt(num))
        if root * root == num:
            result.append(num)
    return result
