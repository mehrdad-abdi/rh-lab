def is_Diff(num):
    # Calculate the alternating sum of the digits
    alt_sum = sum(int(digit) if i % 2 == 0 else -int(digit) for i, digit in enumerate(str(num)))
    # Check if the number is divisible by 11
    return alt_sum % 11 == 0
