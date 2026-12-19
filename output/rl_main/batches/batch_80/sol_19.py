def find_solution(a, b, n):
    for x in range(n + 1):
        if (n - ax) % b == 0:
            y = (n - ax) // b
            return (x, y)
    return None
