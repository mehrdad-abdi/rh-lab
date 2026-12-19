def perfect_squares(lower_bound, upper_bound):
    squares = []
    for num in range(int(lower_bound**0.5) + 1, int(upper_bound**0.5) + 1):
        square = num ** 2
        if lower_bound <= square <= upper_bound:
            squares.append(square)
    return squares

# Check function with provided data points
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
