import math

def next_Perfect_Square(number):
    # Calculate the square root of the given number
    root = math.sqrt(number)
    
    # Find the next integer greater than the square root
    next_int = math.ceil(root)
    
    # Return the square of the next integer
    return next_int * next_int
