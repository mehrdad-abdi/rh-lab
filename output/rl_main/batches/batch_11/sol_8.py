def find_solution(a, b, n):
    x = (n - b) // a
    y = n - a * x
    if a * x + b * y == n:
        return (x, y)
    else:
        return None
