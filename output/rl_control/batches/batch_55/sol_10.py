def is_octagonal(n):
    """
    Calculate the nth octagonal number.
    
    An octagonal number is a figurate number that represents an octagon. The nth octagonal number is given by the formula:
    O(n) = 3n^2 - 2n
    
    :param n: The position in the sequence of octagonal numbers.
    :return: The nth octagonal number.
    """
    return 3 * n * n - 2 * n
