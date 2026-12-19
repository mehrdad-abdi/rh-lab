def find_solution(a, b, n):
    x = n // b
    y = n - a * x
    if x >= 0 and y >= 0:
        return x, y
    return None
