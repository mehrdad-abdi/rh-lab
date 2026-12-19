import math

def perfect_squares(a, b):
    # Ensure a is less than or equal to b for the loop
    if a > b:
        a, b = b, a
    
    # Find the smallest integer whose square is greater than or equal to a
    start = math.ceil(math.sqrt(a))
    # Find the largest integer whose square is less than or equal to b
    end = math.floor(math.sqrt(b))
    
    # Generate and return the list of perfect squares within the range
    return [i**2 for i in range(start, end + 1)]
