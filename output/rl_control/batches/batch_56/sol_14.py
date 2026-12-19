def sum(n, m):
    result = 0
    # Find all divisors of both numbers
    divisors_n = [i for i in range(1, n + 1) if n % i == 0]
    divisors_m = [i for i in range(1, m + 1) if m % i == 0]
    # Find common divisors
    common_divisors = set(divisors_n).intersection(divisors_m)
    # Sum of common divisors
    for divisor in common_divisors:
        result += divisor
    return result
