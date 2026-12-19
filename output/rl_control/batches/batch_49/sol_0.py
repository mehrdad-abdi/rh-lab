def perfect_squares(start, end):
    if start > end:
        start, end = end, start
    return [i**2 for i in range(int(start**0.5) + 1, int(end**0.5) + 1)]
