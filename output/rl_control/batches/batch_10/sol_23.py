def is_octagonal(n):
    """
    Calculate the nth octagonal number.

    An octagonal number is a figurate number that represents an octagon with n sides.
    The nth octagonal number is given by the formula:
    OctagonalNumber(n) = 3n^2 - 2n

    :param n: The position (n-th) of the octagonal number to calculate.
    :return: The nth octagonal number.
    """
    return 3 * n**2 - 2 * n
