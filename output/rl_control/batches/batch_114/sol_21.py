def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    total_sum += sum(int(digit) for digit in str(sub_num))
                elif isinstance(sub_num, str):
                    for char in sub_num:
                        if char.isdigit():
                            total_sum += int(char)
        else:
            if isinstance(num, int):
                total_sum += sum(int(digit) for digit in str(num))
            elif isinstance(num, str):
                for char in num:
                    if char.isdigit():
                        total_sum += int(char)
    return total_sum

# Check function with provided data points
assert sum_of_digits([10,2,56]) == 14
assert sum_of_digits([[10,20,4,5,'b',70,'a']]) == 19
assert sum_of_digits([10,20,-4,5,-70])==19
