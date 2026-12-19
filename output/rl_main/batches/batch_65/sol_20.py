import math

def is_octagonal(n):
    # Calculate the potential octagonal number using the formula
    octagonal_number = 3 * n * n - 2 * n
    # Check if the number is a perfect square
    sqrt_number = int(math.isqrt(octagonal_number))
    # Return True if the square of the sqrt_number equals the octagonal_number, otherwise False
    return sqrt_number * sqrt_number == octagonal_number
