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
def check_solution():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Test failed for input {input_val}. Expected {expected_output}, got {next_Perfect_Square(input_val)}"
    print("All tests passed!")

check_solution()
