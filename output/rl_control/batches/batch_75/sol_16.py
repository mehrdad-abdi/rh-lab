def sum_of_digits(nums):
    def sum_of_digits_in_number(n):
        return sum(int(digit) for digit in str(abs(n)))
    
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            total_sum += sum(sum_of_digits_in_number(item) for item in num)
        else:
            total_sum += sum_of_digits_in_number(num)
    return total_sum
