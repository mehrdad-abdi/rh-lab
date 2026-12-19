def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            total_sum += sum_of_digits(number)
        elif isinstance(number, (int, float)):
            total_sum += sum(int(digit) for digit in str(abs(number)))
        else:
            raise TypeError("Unsupported type in the list.")
    return total_sum
