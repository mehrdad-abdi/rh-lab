import math

def next_Perfect_Square(n):
    # Calculate the square root of n
    root = math.isqrt(n)
    # Calculate the next perfect square
    next_root = root + 1
    return next_root ** 2

# Check function to verify the correctness of the solution
def check_function():
    test_cases = [(35, 36), (6, 9), (9, 16)]
    for n, expected in test_cases:
        result = next_Perfect_Square(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed!")

# Run the check function
check_function()
