import math

def is_perfect_square(n):
    # If the number is negative, it cannot be a perfect square
    if n < 0:
        return False
    
    # Find the square root of the number
    sqrt_n = math.sqrt(n)
    
    # Check if the square root is an integer
    return sqrt_n.is_integer()
