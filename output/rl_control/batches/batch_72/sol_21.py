def find_solution(a, b, n):
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if y * b == n - a * x:
            return (x, y)
    return None
