import math

def perfect_squares(a, b):
    perfect_squares_list = []
    for num in range(a, b + 1):
        root = math.sqrt(num)
        if root.is_integer():
            perfect_squares_list.append(num)
    return perfect_squares_list
