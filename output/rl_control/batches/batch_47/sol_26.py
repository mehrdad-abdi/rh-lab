def find_solution(a, b, n):
    # Iterate over all possible values of x from 0 to n//a
    for x in range(n // a + 1):
        # Calculate the corresponding y using the equation ax + by = n
        if (n - a * x) % b == 0:
            y = (n - a * x) // b
            return (x, y)
    return None
