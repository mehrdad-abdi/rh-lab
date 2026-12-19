def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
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
            bell[i] += bell[j] * comb(i, j)
    return bell[n]

def comb(n, k):
    """
    Calculate the binomial coefficient C(n, k).
    
    Args:
    n (int): The number of items.
    k (int): The number of items to choose.
    
    Returns:
    int: The binomial coefficient.
    """
    if k > n:
        return 0
    if k == 0 or k == n:
        return 1
    return comb(n - 1, k - 1) + comb(n - 1, k)

# Check function to verify the correctness of the solution
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All tests passed!")

check_bell_number()
