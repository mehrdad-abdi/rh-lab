def sum_of_digits(numbers):
    total_sum = 0
    for num in numbers:
        if isinstance(num, (int, float)):  # Check if the element is an integer or float
            total_sum += sum(int(digit) for digit in str(num))  # Sum of digits of each number
    return total_sum
