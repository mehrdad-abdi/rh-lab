def find_solution(a, b, n):
    # Check if there is a solution for the equation ax + by = n
    if n % a == 0 and b > 0:
        x = n // a
        y = 0
    elif n % b == 0 and a > 0:
        y = n // b
        x = 0
    else:
        x = None
        y = None
    return (x, y)
