def find_solution(a, b, n):
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if y >= 0:
            return (x, y)
    return None
