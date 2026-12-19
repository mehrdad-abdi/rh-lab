def find_solution(a, b, n):
    """
    Find integers x and y such that ax + by = n.
    Returns a tuple (x, y) if a solution exists, otherwise returns None.
    """
    for x in range(n // a + 1):
        y = (n - a * x) // b
        if (n - a * x) % b == 0:
            return (x, y)
    return None

# Check function with provided data points
assert find_solution(2, 3, 7) == (2, 1)
assert find_solution(4, 2, 7) == None
assert find_solution(1, 13, 17) == (4, 1)
