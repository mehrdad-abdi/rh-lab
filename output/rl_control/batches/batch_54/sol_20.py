def is_Diff(num):
    # Calculate the sum of digits in the number
    sum_digits = sum(int(digit) for digit in str(num))
    # Check if the number is divisible by 11
    return sum_digits % 11 == 0
