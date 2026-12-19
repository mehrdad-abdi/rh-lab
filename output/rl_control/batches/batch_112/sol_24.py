def find_solution(a, b, n):
    """
    Finds integers x and y such that ax + by = n.
    Returns a tuple (x, y) if a solution exists, otherwise returns None.
    
    :param a: Coefficient of x
    :param b: Coefficient of y
    :param n: The target sum
    :return: A tuple (x, y) if a solution exists, otherwise None
    """
    for x in range(n // a + 1):
        if (n - a * x) % b == 0:
            y = (n - a * x) // b
            return (x, y)
    return None

# Check function with provided data points
assert find_solution(2, 3, 7) == (2, 1)
assert find_solution(4, 2, 7) == None
assert find_solution(1, 13, 17) == (4, 1)
