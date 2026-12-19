def odd_Equivalent(s, n):
    count = 0
    for i in range(n):
        temp = s[-1] + s[:-1]
        s = temp
        if int(s, 2) % 2 != 0:
            count += 1
    return count
