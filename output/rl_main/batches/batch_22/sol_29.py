def odd_Equivalent(s, n):
    count = 0
    for _ in range(n):
        # Rotate the string to the left by one position
        s = s[1:] + s[0]
        # Check if the number of 1s in the rotated string is odd
        if s.count('1') % 2 == 1:
            count += 1
    return count
