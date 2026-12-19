def is_octagonal(n):
    x = int((8 * n + 1)**0.5)
    return x * (x + 1) * 4 == 8 * n
