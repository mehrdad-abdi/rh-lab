def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for item in num:
                if isinstance(item, int):
                    total_sum += item
                elif isinstance(item, str):
                    total_sum += sum(int(digit) for digit in item)
        else:
            total_sum += num
    return total_sum
