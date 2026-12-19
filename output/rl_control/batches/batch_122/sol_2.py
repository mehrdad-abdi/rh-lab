def perfect_squares(start, end):
    squares = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 2):
        square = num * num
        if start <= square <= end:
            squares.append(square)
    return squares
