def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for sub_num in num:
                total_sum += sum(int(digit) for digit in str(abs(sub_num)))
        else:
            total_sum += sum(int(digit) for digit in str(abs(num)))
    return total_sum
