def find_solution(a, b, n):
    if b == 0:
        if n % a == 0:
            return (n // a, 0)
        else:
            return None
    else:
        x = n // b
        y = (n % b) * -1 // a
        return (x, y)
