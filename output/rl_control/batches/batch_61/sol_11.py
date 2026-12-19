def find_solution(a, b, n):
    for x in range(n // a + 1):
        if (n - x * a) % b == 0:
            y = (n - x * a) // b
            return (x, y)
    return None
