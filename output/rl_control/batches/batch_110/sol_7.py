def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    :param n: Integer to find the highest power of 2 for.
    :return: Highest power of 2 less than or equal to n.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for n, expected in test_cases:
        assert highest_Power_of_2(n) == expected, f"Failed for {n}"
    print("All test cases passed!")

check_solution()
