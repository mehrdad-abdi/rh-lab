import math

def is_perfect_square(n):
    """
    Check if the given number is a perfect square.
    
    Args:
    n (int): The number to check.
    
    Returns:
    bool: True if n is a perfect square, False otherwise.
    """
    if n < 0:
        return False
    root = int(math.sqrt(n))
    return root * root == n

# Check function with provided data points
def check():
    assert not is_perfect_square(10)
    assert is_perfect_square(36)
    assert not is_perfect_square(14)
    assert is_perfect_square(14*14)
    assert not is_perfect_square(125)
    assert is_perfect_square(125*125)
    print("All tests passed!")

check()
