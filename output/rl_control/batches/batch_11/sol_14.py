def find_solution(a, b, n):
    # Check if the greatest common divisor of a and b is 1
    if a % b != 0:
        return None
    
    # Calculate the modular inverse of a modulo b
    inv_a = pow(a, -1, b)
    
    # Calculate x and y
    x = (inv_a * (n - (a * inv_a * b))) % b
    y = (n - (a * x)) % b
    
    return (x, y)
