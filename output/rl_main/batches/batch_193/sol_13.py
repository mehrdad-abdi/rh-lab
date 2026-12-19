def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
        elif isinstance(num, list):
            total_sum += sum_of_digits(num)
    return total_sum
