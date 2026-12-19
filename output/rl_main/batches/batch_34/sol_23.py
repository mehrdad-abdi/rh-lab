def perfect_squares(a, b):
    squares = []
    for num in range(a, b + 1):
        if num**0.5 == int(num**0.5):
            squares.append(num)
    return squares
