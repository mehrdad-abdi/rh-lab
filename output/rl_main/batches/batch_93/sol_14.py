def sum_of_digits(nums):
    total = 0
    for num in nums:
        if isinstance(num, list):
            for sub in num:
                if isinstance(sub, int):
                    total += sub
        else:
            total += abs(num)
    return total
