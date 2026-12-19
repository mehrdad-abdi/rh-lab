def sum_of_digits(numbers):
    total = 0
    for num in numbers:
        if isinstance(num, list):
            total += sum_of_digits(num)
        else:
            total += sum(int(digit) for digit in str(num))
    return total
