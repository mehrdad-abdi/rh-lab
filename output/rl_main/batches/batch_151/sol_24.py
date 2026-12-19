def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, (int, float)):
            total_sum += sum(int(digit) for digit in str(abs(num)))
        elif isinstance(num, list):
            total_sum += sum(sum_of_digits(item) for item in num)
    return total_sum
