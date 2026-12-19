def sum_of_digits(nums):
    def digit_sum(n):
        return sum(int(digit) for digit in str(abs(n)))
    
    total_sum = 0
    for num in nums:
        if isinstance(num, list):
            total_sum += sum(digit_sum(item) for item in num)
        else:
            total_sum += digit_sum(num)
    return total_sum

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
