def sum_of_digits(numbers):
    result = 0
    for number in numbers:
        if isinstance(number, int):
            result += sum(int(digit) for digit in str(number))
        elif isinstance(number, list):
            result += sum(sum(int(digit) for digit in str(sub_number)) for sub_number in number)
    return result
