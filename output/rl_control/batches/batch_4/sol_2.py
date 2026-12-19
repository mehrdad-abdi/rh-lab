def perfect_squares(start, end):
    return [i*i for i in range(1, int((end - start + 1)**0.5) + 1) if start <= i*i <= end]
