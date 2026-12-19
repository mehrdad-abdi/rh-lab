def even_binomial_Coeff_Sum(n):
    # Calculate the binomial coefficient (n choose k) using the formula
    # (n! / (k! * (n-k)!)) for even k
    # The sum of even index binomial coefficients is the sum of the coefficients
    # for k = 0, 2, 4, ..., (n-1)/2
    # This can be simplified using properties of binomial coefficients
    # and symmetry
    sum_even = 1
    for k in range(1, n):
        if k % 2 == 0:
            sum_even *= (2 * k) / (k + 1)
    return int(sum_even)
