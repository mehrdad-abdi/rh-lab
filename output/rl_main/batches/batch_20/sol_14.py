def sum_of_digits(numbers):
    # Initialize the sum to zero
    total_sum = 0
    
    # Iterate through each number in the list
    for number in numbers:
        # Check if the number is an integer
        if isinstance(number, int):
            # Calculate the sum of digits for the current number
            digit_sum = sum(int(digit) for digit in str(abs(number)))
            # Add the digit sum to the total sum
            total_sum += digit_sum
        # Check if the number is a list (ignoring non-integer types)
        elif isinstance(number, list):
            total_sum += sum_of_digits(number)  # Recursively sum the digits of the sublist
    return total_sum
