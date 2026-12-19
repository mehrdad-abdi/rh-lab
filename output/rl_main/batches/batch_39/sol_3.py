def find_solution(a, b, n):
    x, y = 0, 0
    while x * a + y * b != n:
        x += 1
        y -= a // b if b else -a
    return (x, y) if x * a + y * b == n else None
