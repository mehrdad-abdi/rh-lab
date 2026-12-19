import math

def perfect_squares(a, b):
    result = []
    for i in range(math.ceil(math.sqrt(a)), math.floor(math.sqrt(b)) + 1):
        square = i * i
        if a <= square <= b:
            result.append(square)
    return result
