def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.
    
    :param n: The upper limit (inclusive).
    :return: The highest power of 2.
    """
    power = 1
    while power <= n:
        power *= 2
    return power // 2  # Return the largest power of 2 less than or equal to n

# Check function to verify the correctness of the solution
def check_solution():
    test_cases = [(10, 8), (19, 16), (32, 32)]
    for n, expected in test_cases:
        result = highest_Power_of_2(n)
        assert result == expected, f"Failed for {n}: expected {expected}, got {result}"
    print("All test cases passed!")

check_solution()
