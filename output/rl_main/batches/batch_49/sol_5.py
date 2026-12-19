import math

def perfect_squares(lower_bound, upper_bound):
    squares = []
    for num in range(math.ceil(math.sqrt(lower_bound)), math.floor(math.sqrt(upper_bound)) + 1):
        square = num * num
        if lower_bound <= square <= upper_bound:
            squares.append(square)
    return squares
