import math

def is_octagonal(n):
    # Calculate the discriminant of the equation for octagonal numbers
    discriminant = 1 + 24 * n
    # Check if the discriminant is a perfect square
    sqrt_discriminant = math.isqrt(discriminant)
    # Calculate the potential octagonal number
    potential_number = (sqrt_discriminant + 1) ** 2 / 6
    # Check if the potential number is an integer
    return potential_number.is_integer()
