def find_solution(a, b, n):
    # Iterate through possible values of x
    for x in range(n // a + 1):
        # Calculate the corresponding value of y
        y = (n - a * x) / b
        # Check if y is an integer
        if y.is_integer():
            return (x, int(y))
    # Return None if no solution is found
    return None
