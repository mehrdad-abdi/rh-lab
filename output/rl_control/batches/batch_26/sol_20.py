def find_solution(a, b, n):
    # Check if the equation has no solution
    if b == 0 and a != 0:
        return None
    # Calculate the greatest common divisor (gcd)
    gcd = a
    if b > 0:
        gcd = gcd(b, a % b)
    # Check if n is divisible by gcd
    if n % gcd != 0:
        return None
    # Calculate the coefficients x and y
    x = (n // gcd) * (b // gcd)
    y = (n // gcd) * (a // gcd)
    return (x, y)
