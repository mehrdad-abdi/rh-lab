def sum_of_digits(nums):
    result = 0
    for num in nums:
        if isinstance(num, list):
            result += sum_of_digits(num)
        elif isinstance(num, int):
            result += sum(map(int, str(num)))
        else:
            result += sum(num)
    return result
