import math

def is_perfect_square(number):
    # Check if the number is negative
    if number < 0:
        return False
    
    # Calculate the square root of the number
    sqrt_num = math.isqrt(number)
    
    # Check if the square of the square root is equal to the original number
    return sqrt_num * sqrt_num == number
