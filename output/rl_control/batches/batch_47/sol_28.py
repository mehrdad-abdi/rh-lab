def find_solution(a, b, n):
    x, y = 0, 0
    while x * a + y * b != n:
        if x < n // a and y < n // b:
            x += 1
        elif x > n // a:
            x -= 1
        else:
            y += 1
    if x * a + y * b == n:
        return (x, y)
    else:
        return None
