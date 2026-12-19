def last_Digit(n):
    """
    This function takes an integer n and returns the last digit of n.
    
    Examples:
    last_Digit(123) == 3
    last_Digit(25) == 5
    last_Digit(30) == 0
    """
    return abs(n) % 10

# Check function with provided data points
def check_solution():
    assert last_Digit(123) == 3, "Test case 1 failed"
    assert last_Digit(25) == 5, "Test case 2 failed"
    assert last_Digit(30) == 0, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
