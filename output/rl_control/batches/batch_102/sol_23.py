def odd_Equivalent(s, num_rotations):
    count_odd = 0
    for _ in range(num_rotations):
        rotated = s[-1] + s[:-1]
        s = rotated
        count_odd += int(rotated.count('1') % 2)
    return count_odd
