def find_solution(a, b, n):
    if a == 0:
        if n % b == 0:
            return (n // b, 0)
        else:
            return None
    else:
        gcd_ab = gcd(a, b)
        a //= gcd_ab
        b //= gcd_ab
        if n % gcd_ab == 0:
            x = (n // gcd_ab) * b
            y = (n // gcd_ab) * a
            return (x, y)
        else:
            return None

def gcd(a, b):
    while b != 0:
        a, b = b, a % b
    return a
