def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        # Rotate the string by one character to the left
        s = s[1:] + s[0]
        # Check if the rotated string has an odd number of '1's
        if s.count('1') % 2 != 0:
            count += 1
    return count
