def is_octagonal(n):
    x = (1 + 8 * n) ** 0.5
    return x.is_integer() and (x - 1) % 3 == 0
