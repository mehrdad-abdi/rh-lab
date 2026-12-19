def find_solution(a, b, n):
    """
    Finds integers x and y that satisfy the equation ax + by = n.
    Returns (x, y) if such integers exist, or None if no solution exists.
    """
    for x in range(n // a + 1):
        if (n - a * x) % b == 0:
            y = (n - a * x) // b
            return (x, y)
    return None
