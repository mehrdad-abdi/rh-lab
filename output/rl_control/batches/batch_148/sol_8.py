import math

def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Bell numbers count the number of ways to partition a set of n elements.
    
    Args:
    n (int): The number of elements to partition.
    
    Returns:
    int: The nth Bell number.
    """
    # Initialize the Bell number array
    bell = [0] * (n + 1)
    bell[0] = 1  # There's one way to partition a set of 0 elements: the empty set
    
    # Calculate Bell numbers using the recurrence relation
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    
    return bell[n]

# Check function to verify the correctness of the generated function
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        assert bell_number(n) == expected, f"Failed for n={n}"
    print("All test cases passed.")

# Run the check function
check_bell_number()
