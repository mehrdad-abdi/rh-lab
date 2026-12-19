def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for sub_number in number:
                total_sum += sum_of_digits(sub_number)
        else:
            total_sum += sum(int(digit) for digit in str(abs(number)))
    return total_sum
