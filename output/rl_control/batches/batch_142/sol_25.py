def sum_of_digits(nums):
    result = []
    for num in nums:
        total = sum(int(digit) for digit in str(abs(num)))
        result.append(total)
    return result
