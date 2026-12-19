def is_Diff(number):
    """
    Check if the given number is divisible by 11.
    
    Args:
    number (int): The number to check.
    
    Returns:
    bool: True if the number is divisible by 11, False otherwise.
    """
    return number % 11 == 0

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(12345, False), (1212112, True), (1212, False)]
    for number, expected in test_cases:
        result = is_Diff(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function
check_function()
