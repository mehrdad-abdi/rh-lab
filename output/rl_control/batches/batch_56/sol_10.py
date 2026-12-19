def sum(a, b):
    divisors_sum = 0
    # Iterate through all possible divisors up to the minimum of a and b
    for i in range(1, min(a, b) + 1):
        if a % i == 0 and b % i == 0:
            divisors_sum += i
    return divisors_sum
