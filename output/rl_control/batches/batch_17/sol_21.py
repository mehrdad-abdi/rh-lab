def is_Diff(num):
    # Initialize sum to zero
    sum = 0
    # Iterate over each digit in the number
    for digit in str(num):
        # Add the digit to the sum after doubling it
        sum += int(digit) * 2
    # Check if the sum is divisible by 11
    return sum % 11 == 0
