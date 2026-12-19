def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            total_sum += sum(sum_of_digits(sublist) for sublist in number)
        else:
            total_sum += sum(int(digit) for digit in str(number))
    return total_sum
