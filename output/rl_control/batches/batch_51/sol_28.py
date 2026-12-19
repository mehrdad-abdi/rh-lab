def perfect_squares(start, end):
    """
    Finds all perfect squares between two given numbers.
    
    Parameters:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares between the given range.
    """
    perfect_squares_list = []
    for num in range(start, end + 1):
        if int(num**0.5)**2 == num:
            perfect_squares_list.append(num)
    return perfect_squares_list
