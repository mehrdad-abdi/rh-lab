def odd_Equivalent(s, n):
    count = 0
    for _ in range(n):
        s = s[1:] + s[0]  # Rotate the binary string by one position to the right
        if int(s, 2) % 2 != 0:  # Check if the rotated string has an odd value
            count += 1
    return count
