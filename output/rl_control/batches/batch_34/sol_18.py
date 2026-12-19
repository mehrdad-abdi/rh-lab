def perfect_squares(start, end):
    squares = []
    for i in range(int(start**0.5) + 1, int(end**0.5) + 1):
        square = i * i
        if square >= start and square <= end:
            squares.append(square)
    return squares
