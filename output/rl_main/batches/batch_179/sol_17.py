def odd_Equivalent(s, k):
    count = 0
    for i in range(k):
        s = s[-1] + s[:-1]
        if int(s, 2) % 2 != 0:
            count += 1
    return count
