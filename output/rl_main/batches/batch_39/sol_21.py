def sum_of_digits(num_list):
    total_sum = 0
    for num in num_list:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        elif isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum
