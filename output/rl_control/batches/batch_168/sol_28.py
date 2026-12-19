def last_Digit(number):
    """
    Find the last digit of a given number.

    Parameters:
    number (int): The number to find the last digit of.

    Returns:
    int: The last digit of the number.
    """
    return abs(number) % 10

# Check function to verify the correctness of the solution
def check_last_Digit():
    test_cases = [(123, 3), (25, 5), (30, 0), (-47, 7)]
    for number, expected in test_cases:
        assert last_Digit(number) == expected, f"Failed for {number}"
    print("All test cases passed!")

check_last_Digit()
