import math

def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    Parameters:
    n (int): The upper limit.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    power = 1
    while power <= n:
        power *= 2
    return power // 2

# Check function to verify the correctness of the solution
def check_solution():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    print("All tests passed!")

check_solution()
