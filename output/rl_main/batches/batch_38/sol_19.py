def is_Diff(n):
    # Initialize sum of digits
    sum_of_digits = 0
    
    # Iterate through each digit in the number
    for digit in str(n):
        sum_of_digits += int(digit)
    
    # Check if the sum is divisible by 11
    return sum_of_digits % 11 == 0
