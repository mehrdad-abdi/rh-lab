def sum(n1, n2):
    divisors_n1 = set()
    divisors_n2 = set()
    # Find divisors of n1
    for i in range(1, n1 + 1):
        if n1 % i == 0:
            divisors_n1.add(i)
    # Find divisors of n2
    for i in range(1, n2 + 1):
        if n2 % i == 0:
            divisors_n2.add(i)
    # Find common divisors
    common_divisors = divisors_n1.intersection(divisors_n2)
    # Calculate the sum of common divisors
    return sum(common_divisors)
