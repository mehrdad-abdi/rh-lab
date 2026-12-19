import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
    :param n: Integer, the number to find the next perfect square for
    :return: Integer, the next perfect square greater than n
    """
    # Calculate the square root of n, round it up, and then square it again
    return int(math.ceil(math.sqrt(n))) ** 2

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(35, 36), (6, 9), (9, 16), (20, 25)]
    for input_val, expected_output in test_cases:
        assert next_Perfect_Square(input_val) == expected_output, f"Failed for {input_val}"
    print("All test cases passed!")

check_solution()
