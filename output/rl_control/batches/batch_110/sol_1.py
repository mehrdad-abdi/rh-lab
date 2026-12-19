def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    Parameters:
    n (int): The upper limit to find the highest power of 2 for.

    Returns:
    int: The highest power of 2 that is less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_highest_Power_of_2():
    assert highest_Power_of_2(10) == 8
    assert highest_Power_of_2(19) == 16
    assert highest_Power_of_2(32) == 32
    print("All tests passed!")

check_highest_Power_of_2()
