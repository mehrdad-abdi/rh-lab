def last_Digit(number):
    """
    Returns the last digit of the given number.

    :param number: int - The number to find the last digit of.
    :return: int - The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(123, 3), (25, 5), (30, 0), (-789, 9), (0, 0)]
    for number, expected in test_cases:
        result = last_Digit(number)
        assert result == expected, f"Failed for {number}: expected {expected}, got {result}"
    print("All test cases passed!")

check_function()
