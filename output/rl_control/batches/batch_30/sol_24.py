import math

def zero_count(numbers):
    total = len(numbers)
    zero_count = numbers.count(0)
    return zero_count / total if total != 0 else 0
