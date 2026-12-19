def catalan_number(n):
    # Initialize the first two Catalan numbers
    if n == 0 or n == 1:
        return 1
    
    # Calculate the nth Catalan number using a recursive approach
    catalan = 0
    for i in range(n):
        catalan += catalan_number(i) * catalan_number(n - 1 - i)
    
    return catalan
