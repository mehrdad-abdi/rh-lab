def sum_of_digits(numbers):
    total = 0
    for number in numbers:
        if isinstance(number, list):
            total += sum_of_digits(number)
        else:
            total += sum(int(digit) for digit in str(number))
    return total
