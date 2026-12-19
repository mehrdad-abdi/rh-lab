import numpy as np

def bell_number(n):
    """
    Calculate the nth Bell number, which represents the number of ways to partition a set of n elements.
    
    Args:
    n (int): The size of the set to partition.
    
    Returns:
    int: The nth Bell number.
    """
    # Initialize a 2D array to store Bell numbers
    bell = np.zeros((n+1, n+1), dtype=int)
    
    # Base case: there is one way to partition a set of 0 elements
    bell[0][0] = 1
    
    # Fill the Bell number array
    for i in range(1, n+1):
        for j in range(i+1):
            if j == 0:
                bell[i][j] = 0
            elif j == i:
                bell[i][j] = 1
            else:
                bell[i][j] = bell[i-1][j-1] + bell[i-1][j]
    
    return int(bell[n][0])

# Check function with provided data points
def check_bell_number():
    assert bell_number(2) == 2
    assert bell_number(10) == 115975
    assert bell_number(56) == 6775685320645824322581483068371419745979053216268760300
    print("All test cases passed.")

# Run the check function
check_bell_number()
