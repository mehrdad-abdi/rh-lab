import math

def perfect_squares(start, end):
    result = []
    for num in range(start, end + 1):
        sqrt_num = int(math.sqrt(num))
        if sqrt_num * sqrt_num == num:
            result.append(num)
    return result
