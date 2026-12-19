def sum_of_digits(nums):
    result = 0
    for num in nums:
        if isinstance(num, list):
            result += sum_of_digits(num)
        elif isinstance(num, int):
            while num > 0:
                result += num % 10
                num //= 10
        else:
            raise ValueError("List or integer expected")
    return result
