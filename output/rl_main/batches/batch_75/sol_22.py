def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for sub_num in num:
                if isinstance(sub_num, int):
                    total_sum += sub_num
        else:
            total_sum += abs(num)
    return total_sum
