import math

def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        root = math.isqrt(num)
        if root * root == num:
            squares.append(num)
    return squares
