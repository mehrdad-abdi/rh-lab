import math

def perfect_squares(a, b):
    # Ensure a is less than or equal to b
    if a > b:
        a, b = b, a
    
    # Calculate the square root of a and the square root of b
    start = math.ceil(math.sqrt(a))
    end = math.floor(math.sqrt(b))
    
    # Generate a list of perfect squares within the specified range
    return [i*i for i in range(start, end + 1)]
