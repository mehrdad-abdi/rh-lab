import math

def even_binomial_Coeff_Sum(n):
    # Calculate the sum of even index binomial coefficients using properties of binomial coefficients
    # Binomial coefficient of 'n' choose 'k' is given by C(n, k) = n! / (k! * (n-k)!)
    # The sum of even index binomial coefficients is C(n, 0) + C(n, 2) + C(n, 4) + ...
    # This is equivalent to 2^((n-1)/2) if n is odd, and 2^(n/2) if n is even
    return 2 ** ((n - 1) // 2) if n % 2 != 0 else 2 ** (n // 2)
