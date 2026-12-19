import math

def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                total_sum += math.fabs(sub_num)
        else:
            total_sum += math.fabs(num)
    return total_sum
