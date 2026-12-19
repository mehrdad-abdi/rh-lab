def highest_Power_of_2(n):
    """
    Finds the highest power of 2 that is less than or equal to n.

    Parameters:
    - n: An integer.

    Returns:
    - An integer, the highest power of 2 less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_solution():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    assert highest_Power_of_2(0) == 1
    assert highest_Power_of_2(1) == 1
    print("All test cases passed!")

# Run the check function
check_solution()
