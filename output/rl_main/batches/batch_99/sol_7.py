import math

def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        sqrt = math.isqrt(num)
        if sqrt * sqrt == num:
            squares.append(num)
    return squares
