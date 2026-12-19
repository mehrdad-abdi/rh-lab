def find_solution(a, b, n):
    x = (n * b) // (a * b)
    y = n - x * a
    if x * a + y * b == n:
        return (x, y)
    else:
        return None
