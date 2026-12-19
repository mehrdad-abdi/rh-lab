def sum_of_digits(numbers):
    result = []
    for number in numbers:
        if isinstance(number, list):
            result.append(sum_of_digits(number))
        else:
            total = 0
            for digit in str(number):
                total += int(digit)
            result.append(total)
    return result
