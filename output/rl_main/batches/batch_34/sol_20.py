import math

def perfect_squares(a, b):
    perfect_squares_list = []
    for i in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = i * i
        if square >= a and square <= b:
            perfect_squares_list.append(square)
    return perfect_squares_list
