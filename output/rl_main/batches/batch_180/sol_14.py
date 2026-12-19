def sum_of_digits(lst):
    total_sum = 0
    for item in lst:
        if isinstance(item, int):
            total_sum += sum(int(digit) for digit in str(item))
        elif isinstance(item, list):
            total_sum += sum_of_digits(item)
    return total_sum
