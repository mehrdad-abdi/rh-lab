def sum_of_digits(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(abs(n)))
    
    return sum(digit_sum(num) for num in nums)
