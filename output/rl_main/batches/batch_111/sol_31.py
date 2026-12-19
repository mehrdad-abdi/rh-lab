import math

def is_octagonal(n):
    # Calculate the octagonal number using the formula
    octagonal_number = n * (3 * n - 2)
    # Check if the calculated number is a perfect square
    sqrt_octagonal = math.isqrt(octagonal_number)
    return sqrt_octagonal * sqrt_octagonal == octagonal_number
