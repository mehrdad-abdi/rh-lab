def is_perfect_square(n):
    if n < 0:
        return False
    s = int(n ** 0.5)
    return s * s == n
