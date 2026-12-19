import math

def bell_number(n):
    """
    Calculate the n-th Bell number.
    
    Args:
    n (int): The index of the Bell number to calculate.
    
    Returns:
    int: The n-th Bell number.
    """
    # Base case: Bell number of 0 is 1
    if n == 0:
        return 1
    # Initialize the Bell numbers
    bell = [0] * (n + 1)
    bell[0] = 1
    # Calculate Bell numbers iteratively
    for i in range(1, n + 1):
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        result = bell_number(n)
        assert result == expected, f"Failed for n={n}. Expected {expected}, got {result}."
    print("All test cases passed.")

# Run the check function
check_bell_number()
