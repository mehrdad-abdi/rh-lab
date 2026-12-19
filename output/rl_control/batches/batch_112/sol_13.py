def is_Diff(number):
    """
    Check if the given number is divisible by 11.
    
    Args:
    number (int): The number to check.
    
    Returns:
    bool: True if the number is divisible by 11, False otherwise.
    """
    return number % 11 == 0

# Test cases
assert is_Diff(12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
