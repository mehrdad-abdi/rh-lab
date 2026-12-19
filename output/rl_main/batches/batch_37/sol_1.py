import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic equation derived from the formula for octagonal numbers
    discriminant = 1 + 24 * n
    # Calculate the positive root of the discriminant to find the potential value of x
    x = (1 + math.sqrt(discriminant)) / 6
    # Check if the calculated x is an integer by comparing it to its rounded value
    return x.is_integer()
