def odd_Equivalent(s, k):
    count = 0
    for i in range(k):
        rotated = s[-1] + s[:-1]
        if sum(int(bit) for bit in rotated) % 2 != 0:
            count += 1
    return count
