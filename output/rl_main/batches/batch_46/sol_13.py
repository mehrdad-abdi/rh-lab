import math

def zero_count(numbers):
    zero_count = 0
    non_zero_count = 0
    for number in numbers:
        if number == 0:
            zero_count += 1
        else:
            non_zero_count += 1
    if non_zero_count == 0:
        return 0
    return zero_count / non_zero_count
