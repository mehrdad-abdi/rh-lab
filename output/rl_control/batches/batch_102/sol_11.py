def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    :param n: The upper limit to search for the power of 2.
    :return: The highest power of 2 less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for input_val, expected_output in test_cases:
        assert highest_Power_of_2(input_val) == expected_output, f"Failed for {input_val}"
    print("All test cases passed.")

# Run the check function to validate the solution
check_function()
