def next_Perfect_Square(n):
    # Round up to the nearest integer
    sqrt_n = int(n ** 0.5) + 1
    # Square the rounded-up integer
    return sqrt_n * sqrt_n
