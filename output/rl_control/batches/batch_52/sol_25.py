def odd_Equivalent(s, num):
    count = 0
    for i in range(num):
        rotated = s[1:] + s[0]
        if int(rotated, 2) % 2 != 0:
            count += 1
    return count
