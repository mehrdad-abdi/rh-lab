import math

def perfect_squares(start, end):
    perfect_squares_list = []
    for num in range(start, end + 1):
        root = math.isqrt(num)
        if root * root == num:
            perfect_squares_list.append(num)
    return perfect_squares_list
