import numpy as np

def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        else:
            total_sum += np.sum(np.abs(np.floor(num)))
    return total_sum
