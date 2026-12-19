import math

def next_Perfect_Square(number):
    """
    Find the next perfect square greater than the given number.

    :param number: The number to find the next perfect square for.
    :return: The next perfect square.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Failed for {input_val}"
    print("All test cases passed!")

check_function()
