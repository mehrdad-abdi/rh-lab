import math

def zero_count(numbers):
    non_zero_count = sum(1 for num in numbers if num != 0)
    zero_count = sum(1 for num in numbers if num == 0)
    return zero_count / non_zero_count if non_zero_count != 0 else 0
