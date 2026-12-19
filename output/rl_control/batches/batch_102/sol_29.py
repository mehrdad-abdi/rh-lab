import math

def is_perfect_square(num):
    """
    Check whether the given number is a perfect square or not.
    
    Parameters:
    num (int): The number to check.
    
    Returns:
    bool: True if the number is a perfect square, False otherwise.
    """
    if num < 0:
        return False
    root = int(math.isqrt(num))
    return root * root == num

# Check function with provided data points
assert not is_perfect_square(10)
assert is_perfect_square(36)
assert not is_perfect_square(14)
assert is_perfect_square(14*14)
assert not is_perfect_square(125)
assert is_perfect_square(125*125)
