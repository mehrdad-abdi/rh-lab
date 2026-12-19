def find_solution(a, b, n):
    for x in range(n // b + 1):
        y = (n - a * x) // b
        if a * x + b * y == n:
            return (x, y)
    return None
