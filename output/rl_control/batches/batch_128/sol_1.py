import math

def next_Perfect_Square(n):
    """
    Find the next perfect square greater than a given number.
    
    Args:
    n (int): The number to find the next perfect square for.
    
    Returns:
    int: The next perfect square greater than n.
    """
    root = math.ceil(math.sqrt(n))
    return (root + 1) ** 2

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for n, expected in test_cases:
        assert next_Perfect_Square(n) == expected, f"Failed for {n}"
    print("All test cases passed.")

check_solution()
