def perfect_squares(start, end):
    """
    Generate a list of perfect squares between the given start and end numbers.
    
    Args:
    start (int): The starting number of the range.
    end (int): The ending number of the range.
    
    Returns:
    list: A list of perfect squares within the specified range.
    """
    # Calculate the smallest square greater than or equal to start
    min_square = (start // 10) * 10 + (10 if start % 10 else 0) ** 2
    
    # Calculate the largest square less than or equal to end
    max_square = (end // 10) * 10 + (10 if end % 10 else 0) ** 2
    
    # Generate the list of perfect squares
    squares = [i**2 for i in range(int(math.sqrt(min_square)), int(math.sqrt(max_square)) + 1)]
    
    return squares
