def catalan_number(n):
    # Base cases
    if n==0 or n==1:
        return 1
    # Recursive formula
    return (2*n - 1) * catalan_number(n-1) / (n + 1)
