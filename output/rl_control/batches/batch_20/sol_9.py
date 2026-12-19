def sum_of_digits(nums):
    def sum_of_digits_in_num(num):
        return sum(int(digit) for digit in str(num) if digit.isdigit())
    
    return [sum_of_digits_in_num(num) for num in nums]
