import numpy as np

def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            total_sum += sum(sum_of_digits(sub_list) for sub_list in number)
        else:
            total_sum += sum(int(digit) for digit in str(number))
    return total_sum
