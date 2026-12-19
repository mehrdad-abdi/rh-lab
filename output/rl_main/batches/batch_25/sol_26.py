import math

def perfect_squares(a, b):
    squares = []
    for num in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        squares.append(num ** 2)
    return squares
