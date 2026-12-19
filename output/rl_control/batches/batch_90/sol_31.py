def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    :param n: The upper limit integer.
    :return: The highest power of 2.
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power

# Test cases
assert highest_Power_of_2(10) == 8
assert highest_Power_of_2(19) == 16
assert highest_Power_of_2(32) == 32
