def even_binomial_Coeff_Sum(n):
    # Initialize sum to 1 (since the sum of all binomial coefficients is 2^n)
    sum_even = 1
    # Iterate through the first (n+1)/2 positions for even coefficients
    for i in range(1, (n+1)//2 + 1):
        # Calculate the binomial coefficient (n choose i) and add it to the sum
        binom_coeff = math.comb(n, i)
        sum_even += binom_coeff
    return sum_even
