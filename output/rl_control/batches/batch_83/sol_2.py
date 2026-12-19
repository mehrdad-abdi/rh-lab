import math

def next_Perfect_Square(n):
    """
    Finds the next perfect square greater than the given number.

    Parameters:
    n (int): The number to find the next perfect square for.

    Returns:
    int: The next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Test failed for input {input_val}"
    print("All tests passed!")

# Running the check function
check_function()
