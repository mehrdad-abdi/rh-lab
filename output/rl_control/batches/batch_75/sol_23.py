def sum_of_digits(nums):
    result = 0
    for num in nums:
        if isinstance(num, list):
            result += sum_of_digits(num)
        else:
            result += sum(int(digit) for digit in str(abs(num)))
    return result

# Test cases
assert sum_of_digits([10,2,56]) == 14
assert sum_of_digits([[10,20,4,5,'b',70,'a']]) == 19
assert sum_of_digits([10,20,-4,5,-70])==19
