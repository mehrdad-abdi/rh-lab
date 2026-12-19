def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Args:
    n (int): The index of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * binomial_coefficient(i - 1, j)
    return bell[n]

def binomial_coefficient(n, k):
    """
    Calculate the binomial coefficient n choose k.
    
    Args:
    n (int): The number of items in the set.
    k (int): The number of items to choose.
    
    Returns:
    int: The binomial coefficient.
    """
    if k > n - k:
        k = n - k
    result = 1
    for i in range(k):
        result *= (n - i)
        result //= (i + 1)
    return result

# Check function to verify the correctness of the solution
def check_bell_number():
    test_cases = [(2, 2), (10, 115975), (56, 6775685320645824322581483068371419745979053216268760300)]
    for n, expected in test_cases:
        assert bell_number(n) == expected, f"Failed for n={n}"
    print("All test cases passed!")

check_bell_number()
