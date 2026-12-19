def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):
            for sub_num in num:
                total_sum += sum(int(digit) for digit in str(sub_num))
        else:
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum

# Test cases
assert sum_of_digits([10,2,56]) == 14
assert sum_of_digits([[10,20,4,5,'b',70,'a']]) == 19
assert sum_of_digits([10,20,-4,5,-70]) == 19
