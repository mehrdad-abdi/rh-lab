def find_solution(a, b, n):
    x = n // b
    y = n - a * x
    if x * a + y * b == n:
        return (x, y)
    else:
        return None
