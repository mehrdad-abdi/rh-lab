import math

def perfect_squares(low, high):
    # Generate a list of squares from the square root of the low number up to the square root of the high number
    squares = [i**2 for i in range(math.ceil(math.sqrt(low)), math.floor(math.sqrt(high)) + 1)]
    return squares
