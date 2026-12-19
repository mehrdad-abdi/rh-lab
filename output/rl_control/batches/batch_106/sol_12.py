def last_Digit(number):
    """
    This function takes an integer and returns the last digit of that integer.
    
    Args:
    number (int): The integer whose last digit is to be found.
    
    Returns:
    int: The last digit of the given number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_function():
    assert last_Digit(123) == 3, "Test case 1 failed"
    assert last_Digit(25) == 5, "Test case 2 failed"
    assert last_Digit(30) == 0, "Test case 3 failed"
    assert last_Digit(-48) == 8, "Test case 4 failed"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
