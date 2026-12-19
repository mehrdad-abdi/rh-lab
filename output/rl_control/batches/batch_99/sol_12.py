def is_Diff(n):
    """
    Check if the given number 'n' is divisible by 11.
    
    Parameters:
    n (int): The number to check.
    
    Returns:
    bool: True if 'n' is divisible by 11, False otherwise.
    """
    return n % 11 == 0

# Test cases
assert is_Diff(12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
