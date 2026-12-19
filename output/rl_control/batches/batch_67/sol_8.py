def perfect_squares(lower, upper):
    # Calculate the smallest square number greater than or equal to lower
    start_square = int(lower**0.5)**2
    # Calculate the largest square number less than or equal to upper
    end_square = int(upper**0.5)**2
    
    # Generate the list of perfect squares between start_square and end_square
    squares = list(range(start_square, end_square + 1, 1))
    return squares
