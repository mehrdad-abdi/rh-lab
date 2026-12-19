def is_Diff(n):
    # Extract the last digit of the number
    last_digit = n % 10
    # Create a new number by removing the last digit
    new_number = n // 10
    # Calculate the difference between the last digit and the sum of the other digits
    diff = last_digit - sum(map(int, str(new_number)))
    # Check if the difference is divisible by 11
    return diff % 11 == 0
