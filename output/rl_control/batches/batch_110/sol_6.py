import math

def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.
    
    Parameters:
    n (int): The number to find the highest power of 2 for.
    
    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    power = 0
    while (2 ** power) <= n:
        power += 1
    return 2 ** (power - 1)

# Check function to verify the correctness of the solution
def check_solution():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    print("All tests passed!")

check_solution()
