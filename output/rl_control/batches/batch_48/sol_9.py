def bell_number(n):
    """
    Calculate the number of ways to partition a set of n elements into non-empty subsets.

    Args:
    n (int): The number of elements in the set.

    Returns:
    int: The number of Bell numbers for n.
    """
    # Base cases for n = 0 and n = 1
    if n == 0:
        return 1
    elif n == 1:
        return 1
    
    # Initialize the Bell numbers array
    bell = [0] * (n + 1)
    bell[0] = 1
    bell[1] = 1
    
    # Calculate Bell numbers using the recursive relation
    for i in range(2, n + 1):
        for j in range(i):
            bell[i] += bell[j] * bell[i - j - 1]
    
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        assert bell_number(n) == expected, f"Failed for n={n}"
    print("All test cases passed!")

check_bell_number()
