import math

def perfect_squares(a, b):
    squares = []
    for i in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        squares.append(i ** 2)
    return squares
