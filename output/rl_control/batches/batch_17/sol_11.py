def perfect_squares(start, end):
    # Initialize the list of perfect squares
    squares = []
    # Iterate through the range from start to end
    for num in range(start, end + 1):
        # Check if the square of the current number is within the range
        if int(num**0.5)**2 == num:
            squares.append(num)
    return squares
