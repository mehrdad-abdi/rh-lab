def sum_of_digits(nums):
    total_sum = 0
    for num in nums:
        # Convert the number to a string to iterate over each digit
        for digit in str(abs(num)):
            total_sum += int(digit)
    return total_sum
