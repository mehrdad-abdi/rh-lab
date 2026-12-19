def perfect_squares(min_num, max_num):
    squares = []
    for num in range(int(min_num**0.5) + 1, int(max_num**0.5) + 1):
        square = num * num
        if min_num <= square <= max_num:
            squares.append(square)
    return squares
