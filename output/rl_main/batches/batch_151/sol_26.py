def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, int):
            total_sum += sum(int(digit) for digit in str(number))
        elif isinstance(number, list):
            total_sum += sum(sum_of_digits(sub_number) for sub_number in number)
        else:
            total_sum += 0  # Ignore non-numeric types
    return total_sum
