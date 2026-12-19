import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic equation
    discriminant = 1 + 8 * n
    # Calculate the two possible solutions for x
    x1 = (-1 + math.sqrt(discriminant)) / 4
    x2 = (-1 - math.sqrt(discriminant)) / 4
    # Check if either solution is an integer
    return x1.is_integer() or x2.is_integer()
