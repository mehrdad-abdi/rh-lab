def find_solution(a, b, n):
    # Calculate the greatest common divisor (gcd) of a and b
    gcd_ab = gcd(a, b)
    # If n is not divisible by gcd_ab, no solution exists
    if n % gcd_ab != 0:
        return None
    # Calculate x and y using the Extended Euclidean Algorithm
    x, y = extended_gcd(a, b)
    # Normalize x and y
    x = (x * n) // gcd_ab
    y = (y * n) // gcd_ab
    return (x, y)
