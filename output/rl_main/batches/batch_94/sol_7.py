def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        if int(s[i % len(s)]) % 2 != 0:
            count += 1
        s = s[1:] + s[0]  # Rotate the string
    return count
