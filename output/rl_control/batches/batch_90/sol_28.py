import math

def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.

    Args:
    n (int): The number to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 less than or equal to n.
    """
    if n < 1:
        return 0
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_function():
    assert highest_Power_of_2(10) == 8, "Test case 1 failed"
    assert highest_Power_of_2(19) == 16, "Test case 2 failed"
    assert highest_Power_of_2(32) == 32, "Test case 3 failed"
    assert highest_Power_of_2(1) == 1, "Test case 4 failed"
    assert highest_Power_of_2(0) == 0, "Test case 5 failed"
    print("All test cases passed!")

# Run the check function
check_function()
