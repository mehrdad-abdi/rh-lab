import math

def perfect_squares(start, end):
    perfect_squares_list = []
    for i in range(math.isqrt(start), math.isqrt(end) + 1):
        square = i * i
        if square >= start and square <= end:
            perfect_squares_list.append(square)
    return perfect_squares_list
