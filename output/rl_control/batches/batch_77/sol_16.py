import math

def next_Perfect_Square(number):
    """
    Find the next perfect square greater than the given number.

    Args:
    number (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than the given number.
    """
    root = math.ceil(math.sqrt(number))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Failed for input: {input_val}"
    print("All test cases passed!")

# Run the check function to verify the solutions
check_function()
