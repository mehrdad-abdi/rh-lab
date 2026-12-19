def highest_Power_of_2(n):
    p = 0
    while (1 << p) <= n:
        p += 1
    return (1 << (p-1))
