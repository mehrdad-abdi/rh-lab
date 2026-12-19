def is_octagonal(n):
    if n < 1:
        return False
    octagonal_n = 3 * n**2 - 2 * n
    return octagonal_n == n * (3 * n - 2)
