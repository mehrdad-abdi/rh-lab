import re

def sum_of_digits(nums):
    result = 0
    for num in nums:
        if isinstance(num, list):
            result += sum_of_digits(num)
        elif isinstance(num, int):
            result += sum(int(digit) for digit in str(num))
    return result
