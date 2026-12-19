def odd_Equivalent(s, rotations):
    count = 0
    for i in range(rotations):
        s = s[1:] + s[0]  # Rotate the string
        if int(s, 2) % 2 != 0:
            count += 1
    return count
