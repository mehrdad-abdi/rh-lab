def odd_Equivalent(s, k):
    count = 0
    for _ in range(k):
        s = s[1:] + s[0]  # Rotate the string
        if int(s, 2) % 2 != 0:
            count += 1
    return count
