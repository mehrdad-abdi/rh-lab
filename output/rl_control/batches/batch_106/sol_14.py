def last_Digit(number):
    """
    Return the last digit of the given integer number.

    Args:
    number (int): The integer number to find the last digit of.

    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(123, 3), (25, 5), (30, 0), (-42, 2), (0, 0)]
    for number, expected in test_cases:
        result = last_Digit(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed successfully.")

# Run the check function to verify the solution
check_solution()
