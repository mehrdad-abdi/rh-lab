import math

def zero_count(numbers):
    total_numbers = len(numbers)
    zero_count = numbers.count(0)
    non_zero_count = total_numbers - zero_count
    return zero_count / non_zero_count
