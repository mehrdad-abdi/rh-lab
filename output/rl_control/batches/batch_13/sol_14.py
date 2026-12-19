def catalan_number(n):
    if n < 0:
        return 0
    # Base case: C(0) and C(1) are defined to be 1
    if n == 0 or n == 1:
        return 1
    # Calculate the nth Catalan number using the recursive formula
    return catalan_number(n - 1) * (4 * n - 2) // (n + 1)
