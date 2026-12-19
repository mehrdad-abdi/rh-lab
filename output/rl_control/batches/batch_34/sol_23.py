def perfect_squares(min_num, max_num):
    squares = []
    for num in range(min_num, max_num + 1):
        if num ** 0.5 == int(num ** 0.5):
            squares.append(num)
    return squares
