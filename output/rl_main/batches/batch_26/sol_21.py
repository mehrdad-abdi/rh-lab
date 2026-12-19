def find_solution(a, b, n):
    x = n // b
    y = n - a * x
    if y < 0:
        return None
    return (x, y)
