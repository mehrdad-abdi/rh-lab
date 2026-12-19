import math

def next_Perfect_Square(number):
    # Calculate the square root of the given number
    root = math.sqrt(number)
    # Find the next whole number
    next_number = math.ceil(root) + 1
    # Return the square of the next number
    return next_number * next_number
