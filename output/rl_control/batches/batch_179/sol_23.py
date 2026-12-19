def odd_Equivalent(s, rotations):
    count = 0
    for _ in range(rotations):
        s = s[1:] + s[0]
        if int(s, 2) % 2 != 0:
            count += 1
    return count
