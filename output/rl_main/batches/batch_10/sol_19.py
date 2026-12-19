import math

def is_octagonal(n):
    if n < 1:
        return False
    # Calculate the discriminant of the quadratic equation
    discriminant = 1 + 8 * n
    # Check if the discriminant is a perfect square
    if discriminant < 0:
        return False
    sqrt_discriminant = int(math.sqrt(discriminant))
    # Check if the solution for n is an integer
    return sqrt_discriminant * sqrt_discriminant == discriminant
