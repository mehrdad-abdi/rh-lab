def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        s = s[1:] + s[0]
        if int(s, 2) % 2 != 0:
            count += 1
    return count
