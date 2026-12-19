import math

def perfect_squares(start, end):
    squares = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num ** 2
        if start <= square <= end:
            squares.append(square)
    return squares

# Test cases
print(perfect_squares(1, 30))  # Output: [1, 4, 9, 16, 25]
print(perfect_squares(50, 100))  # Output: [64, 81, 100]
print(perfect_squares(100, 200))  # Output: [100, 121, 144, 169, 196]
