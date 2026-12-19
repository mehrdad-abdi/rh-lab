def find_solution(a, b, n):
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if b * y == n - a * x:
            return (x, y)
    return None
