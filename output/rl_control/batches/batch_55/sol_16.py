import math

def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to the given integer n.

    Args:
    n (int): The integer to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 that is less than or equal to n.
    """
    if n == 0:
        return 0
    return 1 << (math.floor(math.log2(n)))

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for n, expected in test_cases:
        result = highest_Power_of_2(n)
        assert result == expected, f"Expected {expected}, got {result} for n = {n}"
    print("All test cases passed!")

check_function()
