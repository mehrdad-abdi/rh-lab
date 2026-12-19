def perfect_squares(start, end):
    squares = []
    for num in range(int(start**0.5) + 1, int(end**0.5) + 1):
        if num * num >= start and num * num <= end:
            squares.append(num * num)
    return squares
