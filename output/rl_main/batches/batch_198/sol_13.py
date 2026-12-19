def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        if int(num**0.5)**2 == num:
            squares.append(num)
    return squares
