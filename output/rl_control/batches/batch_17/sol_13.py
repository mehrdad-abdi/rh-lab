def perfect_squares(a, b):
    """
    Generate a list of perfect squares between two numbers.

    Parameters:
    a (int): The start of the range.
    b (int): The end of the range.

    Returns:
    list: A list of perfect squares between a and b.
    """
    # Ensure a is less than or equal to b
    if a > b:
        a, b = b, a
    
    # List to store perfect squares
    squares = []
    
    # Loop through the range
    for i in range(a, b + 1):
        # Check if the number is a perfect square
        if i ** 0.5 == int(i ** 0.5):
            squares.append(i)
    
    return squares
