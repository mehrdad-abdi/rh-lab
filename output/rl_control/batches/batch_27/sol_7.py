import math

def is_perfect_square(n):
    # Take the square root of n
    root = math.sqrt(n)
    # Check if the square of the root is equal to n
    return int(root) * int(root) == n

# Test cases
assert not is_perfect_square(10)
assert is_perfect_square(36)
assert not is_perfect_square(14)
assert is_perfect_square(14*14)
assert not is_perfect_square(125)
assert is_perfect_square(125*125)
