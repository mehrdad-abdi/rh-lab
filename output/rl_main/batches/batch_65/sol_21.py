def is_octagonal(n):
    i = 1
    while True:
        if 3 * i * i - 2 * i == 2 * n:
            return True
        elif 3 * i * i - 2 * i > 2 * n:
            return False
        i += 1
