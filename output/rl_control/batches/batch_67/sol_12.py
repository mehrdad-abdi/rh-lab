import math

def perfect_squares(start, end):
    """
    Finds all perfect squares between two given numbers, inclusive.
    
    Args:
    start (int): The start number of the range.
    end (int): The end number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    start = math.ceil(math.sqrt(start))
    end = math.floor(math.sqrt(end))
    perfect_squares_list = []
    for num in range(start, end + 1):
        perfect_squares_list.append(num ** 2)
    return perfect_squares_list
