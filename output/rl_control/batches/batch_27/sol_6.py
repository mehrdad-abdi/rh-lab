import math

def is_perfect_square(number):
    # Check if the number is negative
    if number < 0:
        return False
    
    # Calculate the square root of the number
    root = math.sqrt(number)
    
    # Check if the square root is an integer
    return root.is_integer()

# Test cases
assert not is_perfect_square(10)
assert is_perfect_square(36)
assert not is_perfect_square(14)
assert is_perfect_square(14*14)
assert not is_perfect_square(125)
assert is_perfect_square(125*125)
