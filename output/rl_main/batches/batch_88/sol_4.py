import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic equation
    discriminant = 1 + 24 * n
    # Check if the discriminant is a perfect square
    if discriminant < 0:
        return False
    sqrt_discriminant = math.isqrt(discriminant)
    # Check if the solution is a positive integer
    if sqrt_discriminant * sqrt_discriminant == discriminant:
        x1 = (1 + sqrt_discriminant) // 6
        x2 = (1 - sqrt_discriminant) // 6
        return x1 > 0 and x2 > 0
    return False
