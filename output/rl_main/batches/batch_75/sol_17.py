def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, (int, float)):
                    total_sum += int(sub_num)
        else:
            total_sum += int(num)
    return total_sum
