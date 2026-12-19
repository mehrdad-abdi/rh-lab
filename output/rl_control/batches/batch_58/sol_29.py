def sum_of_digits(nums):
    total = 0
    for num in nums:
        if isinstance(num, list):
            total += sum_of_digits(num)
        else:
            total += sum(int(digit) for digit in str(abs(num)))
    return total
