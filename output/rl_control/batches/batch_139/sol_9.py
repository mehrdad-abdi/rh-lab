def last_Digit(number):
    """
    Return the last digit of the given number.
    
    Args:
    number (int): The number to find the last digit of.
    
    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_last_digit():
    assert last_Digit(123) == 3, "Test case 1 failed"
    assert last_Digit(25) == 5, "Test case 2 failed"
    assert last_Digit(30) == 0, "Test case 3 failed"
    assert last_Digit(-47) == 7, "Test case 4 failed"
    assert last_Digit(0) == 0, "Test case 5 failed"
    print("All test cases passed!")

check_last_digit()
