def catalan_number(n):
    # Base case: C(0) = 1
    if n == 0:
        return 1
    # Initialize the first two Catalan numbers
    catalan = [1] * (n + 1)
    catalan[1] = 1
    
    # Calculate Catalan numbers using the recurrence relation
    for i in range(2, n + 1):
        catalan[i] = 0
        for j in range(i):
            catalan[i] += catalan[j] * catalan[i - 1 - j]
    
    return catalan[n]
