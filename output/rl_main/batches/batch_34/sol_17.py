def perfect_squares(a, b):
    squares = []
    for i in range(int(a**0.5) + 1, int(b**0.5) + 1):
        squares.append(i**2)
    return squares
