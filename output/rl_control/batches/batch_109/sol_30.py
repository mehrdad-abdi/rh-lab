import math

def bell_number(n):
    """
    Calculate the nth Bell number.
    
    Bell numbers count the number of ways to partition a set of n elements into non-empty subsets.
    
    Args:
    n (int): The order of the Bell number to calculate.
    
    Returns:
    int: The nth Bell number.
    """
    bell = [0] * (n + 1)
    bell[0] = 1  # Base case: B0 is 1
    
    for i in range(1, n + 1):
        bell[i] = sum(bell[j - 1] for j in range(1, i + 1))
    
    return bell[n]

# Check function to verify the correctness of the solution
def check_bell_number():
    assert bell_number(2) == 2, "Test case 1 failed"
    assert bell_number(10) == 115975, "Test case 2 failed"
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300, "Test case 3 failed"
    print("All test cases passed!")

# Run the check function
check_bell_number()
