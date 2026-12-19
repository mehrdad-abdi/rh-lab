def odd_Equivalent(s, n):
    count = 0
    for _ in range(n):
        s = s[-1] + s[:-1]  # Rotate the string by 1 position to the left
        if sum(int(i) for i in s) % 2 != 0:
            count += 1
    return count
