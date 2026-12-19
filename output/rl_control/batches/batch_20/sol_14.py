def sum_of_digits(numbers):
    # Initialize an empty list to store the sum of digits for each number
    result = []
    # Iterate through each number in the input list
    for num in numbers:
        # Initialize the sum of digits for the current number to zero
        sum_digits = 0
        # Handle negative numbers by converting them to positive
        num = abs(num)
        # Iterate through each digit in the number
        while num > 0:
            # Add the last digit to the sum of digits
            sum_digits += num % 10
            # Remove the last digit from the number
            num //= 10
        # Append the sum of digits for the current number to the result list
        result.append(sum_digits)
    # Return the list of sums of digits
    return result
