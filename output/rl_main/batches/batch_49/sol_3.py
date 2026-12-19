import math

def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        root = math.sqrt(num)
        if root.is_integer():
            squares.append(num)
    return squares
