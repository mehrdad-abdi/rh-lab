import math

def is_perfect_square(n):
    # Check if the number is non-negative
    if n < 0:
        return False
    
    # Calculate the square root of the number
    root = math.sqrt(n)
    
    # Check if the square of the integer part of the root equals the original number
    return root.is_integer()

# Test cases to verify the correctness of the function
assert not is_perfect_square(10)
assert is_perfect_square(36)
assert not is_perfect_square(14)
assert is_perfect_square(14*14)
assert not is_perfect_square(125)
assert is_perfect_square(125*125)
