def is_Diff(n):
    """
    Check if a number is divisible by 11.
    
    Parameters:
    n (int): The number to check.
    
    Returns:
    bool: True if n is divisible by 11, False otherwise.
    """
    return n % 11 == 0

# Check function with provided data points
assert is_Diff(12345) == False
assert is_Diff(1212112) == True
assert is_Diff(1212) == False
