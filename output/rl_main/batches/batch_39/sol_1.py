def find_solution(a, b, n):
    x = 0
    while x * a <= n:
        y = (n - x * a) // b
        if x * a + b * y == n:
            return (x, y)
        x += 1
    return None
