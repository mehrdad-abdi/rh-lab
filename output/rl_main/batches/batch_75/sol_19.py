def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for sub_number in number:
                if isinstance(sub_number, int):
                    total_sum += sum(int(digit) for digit in str(sub_number))
                elif isinstance(sub_number, str):
                    for char in sub_number:
                        if char.isdigit():
                            total_sum += int(char)
        else:
            if isinstance(number, int):
                total_sum += sum(int(digit) for digit in str(number))
            elif isinstance(number, str):
                for char in number:
                    if char.isdigit():
                        total_sum += int(char)
    return total_sum
