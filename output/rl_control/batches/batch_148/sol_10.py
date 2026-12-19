from math import factorial

def bell_number(n):
    """
    Calculate the number of ways to partition a set of Bell numbers.
    
    Args:
    n (int): The order of the Bell numbers to calculate.
    
    Returns:
    int: The number of ways to partition a set of Bell numbers up to n.
    """
    bell_numbers = [0] * (n + 1)
    bell_numbers[0] = 1
    for i in range(1, n + 1):
        bell_numbers[i] = 0
        for j in range(i):
            bell_numbers[i] += bell_numbers[j] * factorial(i - j - 1)
    return bell_numbers[n]

# Check function with provided data points
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All tests passed!")

check_bell_number()
