import math

def is_perfect_square(n):
    """
    Check if the given number is a perfect square.
    
    Parameters:
    n (int): The number to check.
    
    Returns:
    bool: True if n is a perfect square, False otherwise.
    """
    if n < 0:
        return False
    root = math.isqrt(n)
    return root * root == n

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [
        (10, False),
        (36, True),
        (14, False),
        (14 * 14, True),
        (125, False),
        (125 * 125, True)
    ]
    
    for n, expected in test_cases:
        result = is_perfect_square(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
