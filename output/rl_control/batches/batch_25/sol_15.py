import math

def is_octagonal(n):
    # Calculate the discriminant of the quadratic equation
    discriminant = 1 + 8 * n
    
    # Check if the discriminant is a perfect square
    if math.isqrt(discriminant) ** 2 == discriminant:
        # Calculate the positive root of the quadratic equation
        root = (1 + math.isqrt(discriminant)) / 2
        # Check if the root is an integer and is an octagonal number
        if root.is_integer() and root > 0:
            return int(root)
    return None
