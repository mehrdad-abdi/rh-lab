import math

def perfect_squares(a, b):
    squares = []
    for num in range(int(math.sqrt(a)), int(math.sqrt(b)) + 1):
        if num * num >= a and num * num <= b:
            squares.append(num * num)
    return squares
