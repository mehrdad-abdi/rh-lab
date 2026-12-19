def perfect_squares(start, end):
    squares = []
    for num in range(start, end + 1):
        root = int(num ** 0.5)
        if root * root == num:
            squares.append(num)
    return squares
