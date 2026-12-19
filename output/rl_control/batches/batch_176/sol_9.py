import math

def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Bell numbers are a sequence of non-negative integers that count the number of ways to partition a set of n elements.
    
    Args:
    n (int): The index of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    bell = [0] * (n + 1)
    bell[0] = 1  # Base case: B0 = 1
    
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_numbers():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All test cases passed!")

check_bell_numbers()
