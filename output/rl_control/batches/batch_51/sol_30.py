import math

def perfect_squares(start, end):
    result = []
    for num in range(math.ceil(math.sqrt(start)), math.floor(math.sqrt(end)) + 1):
        square = num * num
        if start <= square <= end:
            result.append(square)
    return result
