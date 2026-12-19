def perfect_squares(start, end):
    """
    Returns a list of perfect squares between the given start and end numbers (inclusive).
    """
    # Initialize an empty list to store the perfect squares
    squares = []
    # Loop through the range from start to end (inclusive)
    for i in range(start, end + 1):
        # Check if the number is a perfect square
        if int(i**0.5)**2 == i:
            squares.append(i)
    # Return the list of perfect squares
    return squares
