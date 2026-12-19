def find_solution(a, b, n):
    x, y = 0, 0
    for x in range(n // a + 1):
        y = (n - a * x) / b
        if y.is_integer():
            return x, int(y)
    return None
