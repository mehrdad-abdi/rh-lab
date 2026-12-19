def sum_of_digits(nums):
    def digit_sum(n):
        """Calculate the sum of digits of a given number."""
        return sum(int(digit) for digit in str(abs(n)))
    
    return [digit_sum(num) for num in nums]
