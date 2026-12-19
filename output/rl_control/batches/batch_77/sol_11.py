def is_Diff(n):
    # Calculate the difference between the first and last digit
    diff = abs(int(str(n)[0]) - int(str(n)[-1]))
    # Check if the difference is divisible by 11
    return diff % 11 == 0
