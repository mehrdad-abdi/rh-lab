def find_solution(a, b, n):
    # Calculate the greatest common divisor (gcd) of a and b
    gcd_ab = gcd(a, b)
    
    # Check if n is divisible by the gcd of a and b
    if n % gcd_ab != 0:
        return None
    
    # Calculate the multiplicative inverse of b modulo a
    mod_inverse_b = pow(b, -1, a)
    
    # Calculate x and y
    x = (n * mod_inverse_b) % a
    y = (n - (a * x)) // b
    
    return (x, y)
