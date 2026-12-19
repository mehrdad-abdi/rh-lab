def perfect_squares(start, end):
    # Initialize an empty list to store perfect squares
    squares = []
    # Loop through all numbers from start to end
    for num in range(start, end + 1):
        # Check if the square of the number is within the range
        if num * num >= start and num * num <= end:
            squares.append(num * num)
    return squares
