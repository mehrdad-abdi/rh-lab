import math

def perfect_squares(low, high):
    squares = []
    for num in range(low, high + 1):
        if math.isqrt(num) ** 2 == num:
            squares.append(num)
    return squares
