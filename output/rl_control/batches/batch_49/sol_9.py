def is_Diff(number):
    # Calculate the alternating sum of digits
    alternating_sum = sum(int(digit) * (-1) ** i for i, digit in enumerate(str(number)))
    # Check if the number is divisible by 11
    return alternating_sum % 11 == 0
