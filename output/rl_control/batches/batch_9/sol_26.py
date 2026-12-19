def even_binomial_Coeff_Sum(n):
    if n == 0:
        return 0
    elif n == 1:
        return 1
    else:
        # Calculate the binomial coefficient for even indices
        return (2 ** (n - 1))
