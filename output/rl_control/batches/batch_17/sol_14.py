def perfect_squares(start, end):
    # Initialize an empty list to store perfect squares
    squares = []
    
    # Calculate the square root of the start and end values
    start_sqrt = int(start**0.5)
    end_sqrt = int(end**0.5)
    
    # Loop through the range from start_sqrt to end_sqrt (inclusive)
    for i in range(start_sqrt, end_sqrt + 1):
        # Calculate the square of the current number
        square = i * i
        # Append the square to the list
        squares.append(square)
    
    # Return the list of perfect squares
    return squares
