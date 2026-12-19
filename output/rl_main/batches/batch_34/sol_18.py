import math

def perfect_squares(lower, upper):
    result = []
    for i in range(math.ceil(math.sqrt(lower)), math.floor(math.sqrt(upper)) + 1):
        square = i * i
        if lower <= square <= upper:
            result.append(square)
    return result
