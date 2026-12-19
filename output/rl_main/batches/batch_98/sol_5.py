import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic formula
    discriminant = 1 + 8 * n
    # Check if the discriminant is a perfect square
    if discriminant >= 0:
        sqrt_discriminant = int(math.isqrt(discriminant))
        # Check if the quadratic formula gives an integer solution
        a = 1
        b = 8
        c = n
        x = (-b + sqrt_discriminant) / (2 * a)
        y = (-b - sqrt_discriminant) / (2 * a)
        return x.is_integer() or y.is_integer()
    return False
