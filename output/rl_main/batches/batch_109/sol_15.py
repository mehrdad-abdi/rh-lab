import math

def perfect_squares(x, y):
    squares = []
    for num in range(x, y + 1):
        root = math.isqrt(num)
        if root * root == num:
            squares.append(num)
    return squares
