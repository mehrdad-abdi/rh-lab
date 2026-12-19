import math

def perfect_squares(low, high):
    squares = []
    for num in range(low, high + 1):
        root = math.isqrt(num)
        if root * root == num:
            squares.append(num)
    return squares
