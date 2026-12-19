def catalan_number(n):
    # Using the formula for the nth Catalan number
    # C(n) = (2n)! / ((n+1)! * n!)
    return (math.factorial(2 * n)) // ((math.factorial(n + 1)) * math.factorial(n))
