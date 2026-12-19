def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for sub_number in number:
                if isinstance(sub_number, int):
                    total_sum += sum(int(digit) for digit in str(sub_number))
                elif isinstance(sub_number, str):
                    for digit in sub_number:
                        if digit.isdigit():
                            total_sum += int(digit)
        elif isinstance(number, int):
            total_sum += sum(int(digit) for digit in str(number))
    return total_sum
