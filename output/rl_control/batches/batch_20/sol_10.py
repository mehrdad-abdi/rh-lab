def sum_of_digits(numbers):
    result = 0
    for number in numbers:
        if isinstance(number, list):
            for sub_number in number:
                result += sum_of_digits(sub_number)
        elif isinstance(number, int):
            result += sum(int(digit) for digit in str(number))
    return result
