import math

def perfect_squares(low, high):
    # Generate numbers from low to high
    numbers = list(range(low, high + 1))
    
    # Filter out numbers that are not perfect squares
    perfect_squares = [num for num in numbers if math.isqrt(num) ** 2 == num]
    
    return perfect_squares
