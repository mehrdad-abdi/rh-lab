def is_Diff(n):
    # Calculate the alternating sum of digits
    alternate_sum = sum(int(digit) * ((i + 1) % 2) for i, digit in enumerate(str(n)))
    # Check if the alternating sum is divisible by 11
    return alternate_sum % 11 == 0
