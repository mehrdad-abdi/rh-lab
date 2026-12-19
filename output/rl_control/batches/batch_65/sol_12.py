def is_Diff(n):
    if n < 0:
        n = -n  # Make the number positive for simplicity
    while n >= 10:
        n = (n - n % 11) // 10  # Remove the last digit and subtract it from the remaining
    return n == 0
