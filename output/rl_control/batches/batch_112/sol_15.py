def is_Diff(num):
    """
    Check if the given number is divisible by 11.

    Args:
    num (int): The number to check.

    Returns:
    bool: True if the number is divisible by 11, False otherwise.
    """
    return num % 11 == 0

# Check function to verify the correctness of the solution
def check_solution():
    assert is_Diff(12345) == False, "Test case 1 failed"
    assert is_Diff(1212112) == True, "Test case 2 failed"
    assert is_Diff(1212) == False, "Test case 3 failed"
    print("All test cases passed!")

check_solution()
