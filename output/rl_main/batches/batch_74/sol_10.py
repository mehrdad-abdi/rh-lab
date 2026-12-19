import math

def zero_count(numbers):
    non_zero_count = 0
    zero_count = 0
    for num in numbers:
        if num != 0:
            non_zero_count += 1
        else:
            zero_count += 1
    if non_zero_count == 0:
        return 0
    return zero_count / non_zero_count
