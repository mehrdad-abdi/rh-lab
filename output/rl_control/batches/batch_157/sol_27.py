import math

def perfect_squares(start, end):
    perfect_squares_list = []
    for num in range(int(math.sqrt(start)), int(math.sqrt(end)) + 1):
        square = num ** 2
        if start <= square <= end:
            perfect_squares_list.append(square)
    return perfect_squares_list

# Check function with provided data points
assert perfect_squares(1,30)==[1, 4, 9, 16, 25]
assert perfect_squares(50,100)==[64, 81, 100]
assert perfect_squares(100,200)==[100, 121, 144, 169, 196]
