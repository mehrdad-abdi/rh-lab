def last_Digit(n):
    """
    Find the last digit of a given number.

    Parameters:
    n (int): The number to find the last digit of.

    Returns:
    int: The last digit of the number.
    """
    return abs(n) % 10

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(123, 3), (25, 5), (30, 0), (-789, 9), (0, 0)]
    for input_val, expected_output in test_cases:
        assert last_Digit(input_val) == expected_output, f"Failed for {input_val}"
    print("All test cases passed!")

# Run the check function to verify the solution
check_function()
