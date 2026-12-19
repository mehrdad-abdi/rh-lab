import math

def is_perfect_square(number):
    """
    Check whether the given number is a perfect square.
    
    Args:
    number (int): The number to check.
    
    Returns:
    bool: True if the number is a perfect square, False otherwise.
    """
    if number < 0:
        return False
    root = int(math.sqrt(number))
    return root * root == number

# Test cases
assert not is_perfect_square(10)
assert is_perfect_square(36)
assert not is_perfect_square(14)
assert is_perfect_square(14*14)
assert not is_perfect_square(125)
assert is_perfect_square(125*125)
