def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for item in number:
                if isinstance(item, int):
                    total_sum += sum(int(digit) for digit in str(item))
                elif isinstance(item, str) and item.isdigit():
                    total_sum += sum(int(digit) for digit in item)
        else:
            if isinstance(number, int):
                total_sum += sum(int(digit) for digit in str(number))
            elif isinstance(number, str) and number.isdigit():
                total_sum += sum(int(digit) for digit in number)
    return total_sum
