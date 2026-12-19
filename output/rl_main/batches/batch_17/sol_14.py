import math

def perfect_squares(start, end):
    squares = []
    for i in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        squares.append(i**2)
    return squares
