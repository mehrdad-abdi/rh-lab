def catalan_number(n):
    """
    Calculate the nth Catalan number using the formula:
    C(n) = (4n)! / ((n + 1)! * n! * 2^n)
    """
    from math import factorial
    
    if n == 0:
        return 1
    result = factorial(4 * n) // (factorial(n + 1) * factorial(n) * 2 ** n)
    return result

# Check function with provided data points
assert catalan_number(10) == 16796
assert catalan_number(9) == 4862
assert catalan_number(7) == 429
