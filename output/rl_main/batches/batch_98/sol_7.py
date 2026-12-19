import math

def is_octagonal(n):
    equation = 3*n**2 - 2*n
    sqrt_value = math.isqrt(equation)
    return sqrt_value * sqrt_value == equation
