def sum_of_digits(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(n) if digit.isdigit())
    
    return [digit_sum(num) for num in nums]
