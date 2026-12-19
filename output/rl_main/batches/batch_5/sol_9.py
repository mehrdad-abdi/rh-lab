def sum_of_digits(lst):
    total_sum = 0
    for item in lst:
        if isinstance(item, list):
            total_sum += sum_of_digits(item)
        else:
            total_sum += sum(int(digit) for digit in str(item))
    return total_sum
