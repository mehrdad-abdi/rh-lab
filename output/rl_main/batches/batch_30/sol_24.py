import math

def zero_count(numbers):
    total_zeros = sum(1 for num in numbers if num == 0)
    total_non_zeros = len(numbers) - total_zeros
    if total_non_zeros == 0:
        return 0.0
    return total_zeros / total_non_zeros
