import math

def perfect_squares(a, b):
    result = []
    for num in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = num * num
        if a <= square <= b:
            result.append(square)
    return result
