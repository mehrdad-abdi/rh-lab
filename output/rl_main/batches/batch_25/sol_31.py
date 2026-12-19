import math

def perfect_squares(a, b):
    squares = []
    lower_bound = math.ceil(math.sqrt(a))
    upper_bound = math.floor(math.sqrt(b))
    
    for i in range(lower_bound, upper_bound + 1):
        square = i * i
        if square >= a and square <= b:
            squares.append(square)
    
    return squares
