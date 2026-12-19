def perfect_squares(start, end):
    """
    Returns a list of perfect squares between two given numbers.
    
    :param start: The starting number of the range (inclusive).
    :param end: The ending number of the range (inclusive).
    :return: A list of perfect squares within the given range.
    """
    perfect_squares_list = []
    for num in range(start, end + 1):
        if num**0.5 == int(num**0.5):
            perfect_squares_list.append(num)
    return perfect_squares_list
