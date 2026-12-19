def catalan_number(n):
    if n < 0:
        raise ValueError("n must be a non-negative integer")
    if n == 0 or n == 1:
        return 1
    result = 0
    for i in range(n):
        result += catalan_number(i) * catalan_number(n - i - 1)
    return result
