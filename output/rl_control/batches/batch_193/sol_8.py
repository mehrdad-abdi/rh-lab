def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        else:
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum
