import math

def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        sqrt_num = int(math.sqrt(num))
        if sqrt_num * sqrt_num == num:
            squares.append(num)
    return squares
