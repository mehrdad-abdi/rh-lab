def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    total_sum += sub_num
                elif isinstance(sub_num, str):
                    for char in sub_num:
                        if char.isdigit():
                            total_sum += int(char)
        else:
            if isinstance(num, int):
                total_sum += num
            elif isinstance(num, str):
                for char in num:
                    if char.isdigit():
                        total_sum += int(char)
    return total_sum
