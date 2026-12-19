import math

def perfect_squares(start, end):
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        if num * num >= start and num * num <= end:
            squares.append(num * num)
    return squares
