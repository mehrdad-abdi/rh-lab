def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    total_sum += sum(int(digit) for digit in str(sub_num))
                elif isinstance(sub_num, str) and sub_num.isdigit():
                    total_sum += sum(int(digit) for digit in sub_num)
        else:
            if isinstance(num, int):
                total_sum += sum(int(digit) for digit in str(num))
            elif isinstance(num, str) and num.isdigit():
                total_sum += sum(int(digit) for digit in num)
    return total_sum

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
