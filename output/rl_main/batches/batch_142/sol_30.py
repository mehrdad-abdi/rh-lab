def sum_of_digits(lst):
    total_sum = 0
    for num in lst:
        if isinstance(num, (int, float)):
            total_sum += sum(int(digit) for digit in str(abs(num)))
        elif isinstance(num, list):
            total_sum += sum_of_digits(num)
    return total_sum
