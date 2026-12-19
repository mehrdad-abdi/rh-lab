def perfect_squares(low, high):
    """
    Find all perfect squares within the range [low, high].

    :param low: The lower bound of the range.
    :param high: The upper bound of the range.
    :return: A list of perfect squares within the specified range.
    """
    result = []
    for i in range(int(low**0.5), int(high**0.5) + 1):
        square = i ** 2
        if square >= low and square <= high:
            result.append(square)
    return result
