def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            total_sum += sum_of_digits(num)
        elif isinstance(num, int):
            total_sum += sum(int(digit) for digit in str(num))
    return total_sum
