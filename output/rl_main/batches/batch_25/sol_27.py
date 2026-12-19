import math

def perfect_squares(low, high):
    squares = []
    start = math.ceil(math.sqrt(low))
    while start * start <= high:
        squares.append(start * start)
        start += 1
    return squares
