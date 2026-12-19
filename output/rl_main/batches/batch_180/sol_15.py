def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        elif isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
        else:
            raise ValueError("Invalid input type")
    return total_sum
