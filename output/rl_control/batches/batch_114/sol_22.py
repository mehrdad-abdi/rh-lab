def sum_of_digits(numbers):
    def digit_sum(num):
        return sum(int(digit) for digit in str(abs(num)))
    
    return [digit_sum(num) for num in numbers]

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
