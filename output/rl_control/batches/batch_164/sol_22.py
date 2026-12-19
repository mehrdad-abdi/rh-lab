import math

def bell_number(n):
    """
    Calculate the number of ways to partition a set of n elements using Bell numbers.
    
    Args:
    n (int): The number of elements.
    
    Returns:
    int: The number of Bell numbers for n elements.
    """
    if n == 0:
        return 1
    bell = [0] * (n + 1)
    bell[0] = 1
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * math.comb(i - 1, j)
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All tests passed!")

check_bell_number()
