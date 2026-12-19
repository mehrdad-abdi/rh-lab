def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        elif isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
        elif isinstance(num, float):
            total_sum += sum(int(digit) for digit in str(int(num)))
    return total_sum
