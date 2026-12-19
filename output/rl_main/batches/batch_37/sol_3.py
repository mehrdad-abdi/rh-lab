import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic equation a^2 - 4*a*b = 0
    discriminant = 4 * n**2 - 1
    # Check if the discriminant is a perfect square
    if discriminant < 0 or math.isqrt(discriminant) ** 2 != discriminant:
        return False
    # Calculate the positive root of the quadratic equation
    x = (2 * n + math.isqrt(discriminant)) // 2
    # Check if the root is an integer
    if x % 1 == 0:
        return True
    return False
