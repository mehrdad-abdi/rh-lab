def next_Perfect_Square(num):
    # Calculate the square root of the given number
    root = int(num**0.5)
    # Calculate the next perfect square
    next_square = (root + 1) ** 2
    return next_square

# Check function with provided data points
assert next_Perfect_Square(35) == 36
assert next_Perfect_Square(6) == 9
assert next_Perfect_Square(9) == 16
