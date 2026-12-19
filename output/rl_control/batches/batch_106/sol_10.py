def last_Digit(number):
    """
    Return the last digit of a given number.

    Examples:
    >>> last_Digit(123)
    3
    >>> last_Digit(25)
    5
    >>> last_Digit(30)
    0
    """
    if number < 0:
        number = -number  # Make the number positive if it is negative
    return number % 10

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(123, 3), (25, 5), (30, 0), (-42, 2), (0, 0)]
    for number, expected in test_cases:
        result = last_Digit(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function
check_solution()
