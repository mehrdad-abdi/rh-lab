import math

def is_perfect_square(number):
    """
    Check if the given number is a perfect square.
    
    Args:
    number (int): The number to check.
    
    Returns:
    bool: True if the number is a perfect square, False otherwise.
    """
    if number < 0:
        return False
    root = int(math.isqrt(number))
    return root * root == number

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = {
        10: False,
        36: True,
        14: False,
        14*14: True,
        125: False,
        125*125: True
    }
    
    for number, expected in test_cases.items():
        result = is_perfect_square(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function
check_solution()
