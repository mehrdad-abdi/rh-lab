def sum_of_digits(numbers):
    total = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                total += sum(int(digit) for digit in str(sub_num))
        else:
            total += sum(int(digit) for digit in str(num))
    return total
