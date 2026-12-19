def find_solution(a, b, n):
    x, y = 0, 0
    while x * a + y * b == n:
        if x == y:
            return (x, y)
        x += 1
        y += 1
    return None
