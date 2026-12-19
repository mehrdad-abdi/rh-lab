def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, int):
            total_sum += sum(int(digit) for digit in str(number))
        elif isinstance(number, list):
            total_sum += sum_of_digits(number)
    return total_sum
