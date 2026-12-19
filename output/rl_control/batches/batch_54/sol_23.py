def is_Diff(num):
    # Calculate the difference between the sum of digits at odd positions and even positions
    diff = abs(sum(int(digit) for i, digit in enumerate(str(num)) if i % 2 == 1) - sum(int(digit) for i, digit in enumerate(str(num)) if i % 2 == 0))
    # Check if the difference is divisible by 11
    return diff % 11 == 0
