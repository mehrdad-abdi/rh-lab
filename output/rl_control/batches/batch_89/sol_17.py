import math

def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    Parameters:
    - n: An integer.

    Returns:
    - An integer representing the highest power of 2 less than or equal to n.
    """
    if n <= 1:
        return n
    else:
        return 2 ** (int(math.log2(n)))

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for input_val, expected_output in test_cases:
        assert highest_Power_of_2(input_val) == expected_output, f"Test failed for input {input_val}. Expected {expected_output}, got {highest_Power_of_2(input_val)}"
    print("All test cases passed!")

check_function()
