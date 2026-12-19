def sum_of_digits(lst):
    total_sum = 0
    for item in lst:
        if isinstance(item, int):
            total_sum += sum(int(digit) for digit in str(abs(item)))
        elif isinstance(item, list):
            total_sum += sum_of_digits(item)
    return total_sum

# Test cases
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
