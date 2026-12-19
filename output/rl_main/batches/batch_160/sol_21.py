def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, int):
            total_sum += sum(int(digit) for digit in str(number))
        elif isinstance(number, list):
            total_sum += sum_of_digits(number)
        elif isinstance(number, str):
            total_sum += sum(int(char) for char in number if char.isdigit())
    return total_sum
