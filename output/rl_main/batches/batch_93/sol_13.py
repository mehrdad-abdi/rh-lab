def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, int):  # Check if the element is an integer
            total_sum += sum(int(digit) for digit in str(num))
        else:
            total_sum += sum(int(digit) for digit in str(abs(num)))  # Sum digits of negative numbers
    return total_sum
