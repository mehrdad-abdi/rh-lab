def last_Digit(number):
    """
    Find the last digit of a given number.

    :param number: An integer whose last digit is to be found.
    :return: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(123, 3), (25, 5), (30, 0), (147, 7), (-987, 7)]
    for number, expected in test_cases:
        result = last_Digit(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function
check_solution()
