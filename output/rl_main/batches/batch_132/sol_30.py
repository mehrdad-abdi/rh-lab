def perfect_squares(a, b):
    squares = []
    for num in range(a, b + 1):
        if int(num**0.5)**2 == num:
            squares.append(num)
    return squares
