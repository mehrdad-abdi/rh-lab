import math

def next_Perfect_Square(num):
    # Calculate the square root of the given number
    sqrt_num = math.sqrt(num)
    
    # Round up to the nearest integer
    next_sqrt = math.ceil(sqrt_num)
    
    # Return the square of the next integer
    return next_sqrt ** 2
