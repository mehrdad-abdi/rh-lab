def odd_Equivalent(s, k):
    count = 0
    for _ in range(k):
        if int(s) % 2 != 0:
            count += 1
        s = s[1:] + s[0]  # Rotate the string
    return count
