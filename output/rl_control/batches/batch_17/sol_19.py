def is_Diff(n):
    # Calculate the difference between the sum of digits at even positions and the sum of digits at odd positions
    sum_even = sum(int(digit) for i, digit in enumerate(str(n)) if i % 2 == 0)
    sum_odd = sum(int(digit) for i, digit in enumerate(str(n)) if i % 2 != 0)
    
    # Check if the difference is divisible by 11
    return (sum_even - sum_odd) % 11 == 0
