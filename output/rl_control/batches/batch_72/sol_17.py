def find_solution(a, b, n):
    """
    Find integers x and y such that ax + by = n.
    
    Args:
    a (int): The coefficient of x.
    b (int): The coefficient of y.
    n (int): The number to solve for.
    
    Returns:
    tuple: A tuple (x, y) if a solution exists, otherwise None.
    """
    for x in range(n // a + 1):
        if (n - a * x) % b == 0:
            y = (n - a * x) // b
            return (x, y)
    return None
