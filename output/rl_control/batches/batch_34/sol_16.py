def perfect_squares(low, high):
    squares = []
    for num in range(low, high + 1):
        if num * num <= high:
            squares.append(num * num)
    return squares
