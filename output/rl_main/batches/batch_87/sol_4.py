import math

def perfect_squares(a, b):
    squares = []
    for num in range(a, b + 1):
        root = int(math.sqrt(num))
        if root * root == num:
            squares.append(num)
    return squares
