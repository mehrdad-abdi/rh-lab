from math import factorial

def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    bell = [0] * (n + 1)
    bell[0] = 1
    
    for i in range(1, n + 1):
        bell[i] = 0
        for j in range(i):
            bell[i] += bell[j] * factorial(i - j - 1)
    
    return bell[n]

# Check function with provided data points
def check_bell_numbers():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All checks passed.")

check_bell_numbers()
