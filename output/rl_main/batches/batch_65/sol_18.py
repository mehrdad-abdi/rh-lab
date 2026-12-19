import math

def is_octagonal(n):
    # Calculate the discriminant
    discriminant = 1 + 24 * n
    # Calculate the two potential roots
    root1 = (-1 + math.sqrt(discriminant)) / 6
    root2 = (-1 - math.sqrt(discriminant)) / 6
    # Check if either root is a natural number
    if root1 > 0 and root1.is_integer():
        return int(root1)
    elif root2 > 0 and root2.is_integer():
        return int(root2)
    return None
