import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than the given number n.
    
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
    for n, expected in test_cases:
        result = next_Perfect_Square(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed successfully.")

# Run the check function to verify the solution
check_function()
