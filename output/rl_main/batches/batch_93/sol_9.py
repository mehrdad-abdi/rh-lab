def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, int):
            total_sum += sum(int(digit) for digit in str(abs(number)))
        elif isinstance(number, list):
            total_sum += sum(sum_of_digits(sublist) for sublist in number)
        elif isinstance(number, str):
            total_sum += sum(int(digit) for digit in number)
    return total_sum
