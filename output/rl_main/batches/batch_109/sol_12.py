import math

def perfect_squares(a, b):
    squares = []
    for num in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = num ** 2
        if a <= square <= b:
            squares.append(square)
    return squares
