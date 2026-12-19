def sum_of_digits(num_list):
    total_sum = 0
    for num in num_list:
        if isinstance(num, list):
            total_sum += sum(sum_of_digits(sub_list) for sub_list in num)
        else:
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum
