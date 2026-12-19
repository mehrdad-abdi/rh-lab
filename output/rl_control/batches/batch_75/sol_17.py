def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for sublist in number:
                if isinstance(sublist, (int, float)):
                    total_sum += abs(sublist)
        elif isinstance(number, int) or isinstance(number, float):
            total_sum += abs(number)
    return total_sum
