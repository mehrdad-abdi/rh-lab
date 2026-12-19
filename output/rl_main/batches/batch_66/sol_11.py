def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            for item in num:
                if isinstance(item, int):
                    total_sum += item
        else:
            total_sum += num
    return total_sum
