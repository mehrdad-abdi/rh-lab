def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                total_sum += sum(int(digit) for digit in str(sub_num))
        else:
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum
