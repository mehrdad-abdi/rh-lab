def sum_of_digits(numbers):
    result = []
    for num in numbers:
        if isinstance(num, list):
            # If the element is a list, sum the digits recursively
            result.append(sum_of_digits(num))
        else:
            # If the element is an integer, sum its digits
            sum_digits = 0
            for digit in str(abs(num)):
                sum_digits += int(digit)
            result.append(sum_digits)
    return result

# Check function with provided data points
assert sum_of_digits([10,2,56])==14
assert sum_of_digits([[10,20,4,5,'b',70,'a']])==19
assert sum_of_digits([10,20,-4,5,-70])==19
