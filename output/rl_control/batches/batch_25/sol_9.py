def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    :param n: The position of the octagonal number to calculate.
    :return: The nth octagonal number.
    """
    # The formula to calculate the nth octagonal number is 3n^2 - 2n
    return 3 * n ** 2 - 2 * n
