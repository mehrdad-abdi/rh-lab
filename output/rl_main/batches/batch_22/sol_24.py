def odd_Equivalent(s, n):
    count = 0
    for _ in range(n):
        s = s[-1] + s[:-1]  # Rotate the string by 1 position to the left
        if int(s, 2) % 2 != 0:  # Check if the new string has an odd binary value
            count += 1
    return count
