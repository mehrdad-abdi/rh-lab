def highest_Power_of_2(n):
    """
    Find the highest power of 2 that is less than or equal to n.

    :param n: Integer
    :return: Integer
    """
    power = 1
    while power * 2 <= n:
        power *= 2
    return power
