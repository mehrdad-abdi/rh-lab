def perfect_squares(x, y):
    squares = []
    for i in range(int(x**0.5) + 1, int(y**0.5) + 1):
        if i**2 >= x and i**2 <= y:
            squares.append(i**2)
    return squares
