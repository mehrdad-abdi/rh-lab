def is_Diff(n):
    # Calculate the alternating sum of digits
    alt_sum = sum(int(digit) * (-1 if i % 2 else 1) for i, digit in enumerate(str(n)))
    # Check if the number is divisible by 11
    return alt_sum % 11 == 0
