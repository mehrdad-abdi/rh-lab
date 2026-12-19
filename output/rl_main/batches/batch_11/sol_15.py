def find_solution(a, b, n):
    if b == 0:
        if n % a == 0:
            return (n // a, 0)
        else:
            return None
    else:
        x = n // a
        y = (n - x * a) // b
        if (n - x * a) % b == 0:
            return (x, y)
        else:
            return None
