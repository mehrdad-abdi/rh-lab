import math

def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        if math.isqrt(num) ** 2 == num:
            squares.append(num)
    return squares
