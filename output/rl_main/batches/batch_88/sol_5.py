def is_octagonal(n):
    x = int(((1 + 8 * n) ** 0.5 + 1) / 4)
    return 3 * x * (x - 1) == 2 * n
