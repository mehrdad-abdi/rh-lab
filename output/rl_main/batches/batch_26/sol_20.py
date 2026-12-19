import math

def find_solution(a, b, n):
    # Calculate the greatest common divisor of a and b
    gcd = math.gcd(a, b)
    
    # If n is not divisible by gcd, no solution exists
    if n % gcd != 0:
        return None
    
    # Calculate x and y using the extended Euclidean algorithm
    x = (n // gcd) * a
    y = (n // gcd) * b
    
    # Ensure x is positive and y is negative
    if x < 0:
        x = -x
        y = -y
    
    return (x, y)
