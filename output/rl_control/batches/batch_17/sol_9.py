import math

def perfect_squares(start, end):
    # List to store perfect squares
    squares = []
    # Loop through the range to find perfect squares
    for num in range(start, end + 1):
        # Check if the square root of the number is an integer
        if math.isqrt(num) ** 2 == num:
            squares.append(num)
    return squares
