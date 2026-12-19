def odd_Equivalent(s, n):
    # Initialize the count of numbers with odd value
    count = 0
    # Loop through each possible rotation
    for i in range(n):
        # Rotate the string by one character to the right
        s = s[-1] + s[:-1]
        # Check if the last character of the rotated string is odd
        if int(s[-1]) % 2 != 0:
            count += 1
    return count
