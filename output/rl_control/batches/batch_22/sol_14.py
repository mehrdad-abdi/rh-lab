def catalan_number(n):
    # Base case: the 0th and 1st Catalan numbers are 1
    if n == 0 or n == 1:
        return 1
    # Calculate the n-th Catalan number using the formula C(n) = (2n)! / (n! * (n+1)!)
    factorial_n = 1
    factorial_n1 = 1
    factorial_n2 = 1
    for i in range(2, n + 1):
        factorial_n *= i
        factorial_n1 *= i
        factorial_n2 *= i * (i + 1)
    return factorial_n // (factorial_n1 * factorial_n2)
