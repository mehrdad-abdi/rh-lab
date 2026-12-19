import math

def perfect_squares(lower_bound, upper_bound):
    squares = []
    for num in range(math.ceil(math.sqrt(lower_bound)), math.floor(math.sqrt(upper_bound)) + 1):
        squares.append(num ** 2)
    return squares
