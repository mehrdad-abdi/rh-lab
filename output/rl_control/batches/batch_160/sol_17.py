def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            for sub_number in number:
                total_sum += sum(int(digit) for digit in str(sub_number))
        else:
            total_sum += sum(int(digit) for digit in str(number))
    return total_sum

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
