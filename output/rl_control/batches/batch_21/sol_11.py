def even_binomial_Coeff_Sum(n):
    # Initialize the sum to 0
    sum_even = 0
    # Iterate through the range from 0 to n-1
    for i in range(n):
        # Calculate the binomial coefficient for the current index
        binom_coeff = math.comb(n, i)
        # Check if the index is even
        if i % 2 == 0:
            # Add the even binomial coefficient to the sum
            sum_even += binom_coeff
    # Return the sum of even binomial coefficients
    return sum_even
