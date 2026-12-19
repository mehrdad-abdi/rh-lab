import math

def perfect_squares(a, b):
    squares = []
    for i in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = i * i
        if square >= a and square <= b:
            squares.append(square)
    return squares
