import math

def next_Perfect_Square(n):
    root = math.isqrt(n)  # Calculate the integer square root
    if root * root == n:  # If the square of the root equals the original number
        return (root + 1) ** 2  # Return the square of the next integer
    else:
        return (root + 1) ** 2  # Otherwise, return the square of the next integer

# Test cases to verify the correctness of the function
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
