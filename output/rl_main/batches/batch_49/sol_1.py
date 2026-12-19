import math

def perfect_squares(start, end):
    squares = []
    for i in range(math.isqrt(start), math.isqrt(end) + 1):
        square = i * i
        if start <= square <= end:
            squares.append(square)
    return squares
