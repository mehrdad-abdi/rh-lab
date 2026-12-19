def perfect_squares(a, b):
    squares = []
    for num in range(int(a**0.5) + 1, int(b**0.5) + 1):
        squares.append(num * num)
    return squares
