import math

def next_Perfect_Square(number):
    """
    Calculate the smallest perfect square greater than the given number.
    
    Args:
    number (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than the given number.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function with provided data points
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for number, expected in test_cases:
        result = next_Perfect_Square(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
