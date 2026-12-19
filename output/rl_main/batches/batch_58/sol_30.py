def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, list):  # Check if the element is a list
            for item in num:
                total_sum += sum(int(digit) for digit in str(item))  # Sum the digits of each number in the list
        else:
            total_sum += sum(int(digit) for digit in str(num))  # Sum the digits of the single number
    return total_sum
