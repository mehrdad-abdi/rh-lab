def odd_Equivalent(s, n):
    # Rotate the string n times
    rotated = s * (n // len(s)) + s[:n % len(s)]
    # Count the number of characters that are '1' in the rotated string
    return rotated.count('1')
