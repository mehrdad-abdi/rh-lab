def sum_of_digits(numbers):
    total_sum = 0
    for number in numbers:
        if isinstance(number, list):
            total_sum += sum(sum_of_digits(sub_list) for sub_list in number)
        else:
            total_sum += sum(int(digit) for digit in str(number))
    return total_sum

# Check function
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
