import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        root = math.sqrt(num)
        if root.is_integer():
            result.append(num)
    return result
