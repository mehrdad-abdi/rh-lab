def odd_Equivalent(s, rotations):
    def rotate_string(s):
        return s[1:] + s[0]

    count = 0
    for _ in range(rotations):
        s = rotate_string(s)
        if int(s, 2) % 2 != 0:
            count += 1

    return count
