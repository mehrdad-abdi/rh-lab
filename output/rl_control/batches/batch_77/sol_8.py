def is_Diff(num):
    # Calculate the alternating sum of digits
    alt_sum = 0
    for digit in str(num):
        alt_sum += int(digit) * (-1) ** (int(digit) % 2)
    # Check if the absolute value of the alternating sum is divisible by 11
    return abs(alt_sum) % 11 == 0
