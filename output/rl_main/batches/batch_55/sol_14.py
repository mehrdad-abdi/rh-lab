def is_octagonal(n):
    x = (8 * n + 1) ** 0.5
    return x.is_integer() and (8 * n + 1) % 3 == 0
