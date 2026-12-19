def sum_of_digits(numbers):
    result = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    result += sub_num
                elif isinstance(sub_num, str):
                    result += sum(int(digit) for digit in sub_num)
        else:
            result += sum(int(digit) for digit in str(num))
    return result
