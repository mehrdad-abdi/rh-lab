def find_solution(a, b, n):
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if (n - a * x) % b == 0:
            return (x, y)
    return None
