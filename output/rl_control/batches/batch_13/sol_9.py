def catalan_number(n):
    # Base case: C(0) and C(1) are both 1
    if n == 0 or n == 1:
        return 1
    # Recursive case: C(n) = (2n choose n) / (n + 1)
    else:
        return (2 * n) * catalan_number(n - 1) // (n + 1)
