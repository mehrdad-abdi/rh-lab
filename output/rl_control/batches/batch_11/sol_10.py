def find_solution(a, b, n):
    # Check if there is a solution for the equation ax + by = n
    if n % gcd(a, b) != 0:
        return None
    
    # Calculate the coefficients of the Bezout's identity
    x0, y0 = 1, 0
    x1, y1 = 0, 1
    
    while b != 0:
        q = a // b
        a, b = b, a % b
        x0, x1 = x1, x0 - q * x1
        y0, y1 = y1, y0 - q * y1
    
    # Adjust the solution to satisfy the condition ax + by = n
    if x0 < 0:
        x0 += b
        y0 -= a
    elif y0 < 0:
        x0 -= a
        y0 += b
    
    return (x0, y0)
