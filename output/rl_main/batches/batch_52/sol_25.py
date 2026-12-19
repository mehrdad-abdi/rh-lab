def odd_Equivalent(s, num):
    count = 0
    for _ in range(num):
        s = s[1:] + s[0]
        if int(s, 2) % 2 != 0:
            count += 1
    return count
