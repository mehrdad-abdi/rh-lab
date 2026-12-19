def bell_number(n):
    if n == 0:
        return 1
    else:
        return bell_number(n-1) + n * bell_number(n-2)
